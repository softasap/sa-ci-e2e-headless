import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_browser_binary(host):
    # Exactly one container-usable browser binary exists per platform
    # (google-chrome on Ubuntu, chromium elsewhere).
    b = host.run("sh -c 'for c in /usr/bin/google-chrome /usr/bin/chromium /usr/bin/chromium-browser; do "
                 "[ -x $c ] && $c --version && exit 0; done; exit 1'")
    assert b.rc == 0
    assert 'version' in b.stdout.lower()


def test_java_binary(host):
    java = host.run('/usr/bin/java -version')
    assert java.rc == 0
    # java -version reports on stderr
    assert 'version' in (java.stderr or '')

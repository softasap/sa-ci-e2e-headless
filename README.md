sa-ci-e2e-headless
==================

Swiss knife play to get some e2e up and running on your build server.

Installs a headless browser E2E testing stack: Selenium server (optional, pinned
GitHub release), chromium / Google Chrome / firefox (optional, distro-tracked)
with headless support via xvfb. Optionally installs java & nodejs (nvm) if
needed. Since Selenium 4.6 the server bundles **Selenium Manager**, which
auto-resolves chromedriver/geckodriver at session time — no driver pinning
needed.

Supported platforms
-------------------

Ubuntu (jammy, noble), Debian (bookworm, trixie), EL9 (rocky9), Alpine.

Install shape per platform:

* **Ubuntu** — chromium and firefox apt packages are snap-only transitional
  packages (broken inside containers/CI), so the role installs **Google
  Chrome** (real .deb from dl.google.com, amd64) when
  `browser_google_chrome: true`; the chromium flag is reported as skipped.
* **Debian** — real distro packages: `chromium` + `chromium-driver`,
  `firefox-esr`.
* **EL9 (rocky9)** — `chromium` from EPEL (installed automatically),
  `firefox` from AppStream, xvfb via `xorg-x11-server-Xvfb`.
* **Alpine** — `chromium` from the community repo, xvfb via `xvfb-run`
  (installed, but no service managed — alpine runs openrc).

Discontinued tooling (2026 port)
--------------------------------

The legacy role installed tools that upstream has since discontinued. They are
dropped from this role:

* **PhantomJS** (`browser_phantomjs`) — development suspended March 2018,
  repository archived May 2023 (ariya/phantomjs#15344). Last stable 2.1.1
  (2016). Replaced upstream by headless Chrome/Chromium.
* **Protractor** — deprecated August 2023, end-of-life September 2023;
  the npm package is marked deprecated. Migration path upstream: Cypress /
  Playwright / Puppeteer.
* **webdriver-manager** + the `webdriver` service — EOL along with Protractor
  (angular/webdriver-manager#517). Selenium 4.6+ ships Selenium Manager which
  handles browser drivers natively, so the standalone driver manager and its
  service are gone.
* **chromedriver pinned via npm** — replaced by Selenium Manager
  (https://www.selenium.dev/documentation/selenium_manager/).

If you still need any of the above, pin the pre-2026 version of this role.

Version facts (2026 port)
-------------------------

* `selenium_version`: **2.49.1 → 4.55.0** (current upstream stable per
  selenium.dev/downloads). Download moved from the retired
  `selenium-release.storage.googleapis.com` bucket to GitHub releases
  (`SeleniumHQ/selenium`), and the artifact name dropped the legacy
  `-standalone` suffix.
* `nvm_version`: **0.31.1 → 0.42.0** (current nvm-sh release), repo moved
  `creationix/nvm` → `nvm-sh/nvm`.
* `nodejs_version`: **6.9.2 → 26** (Node.js 26 "Lithium" is the Active LTS
  line as of December 2026).

Example of usage (all parameters are optional)
----------------------------------------------

Simple

```YAML
  roles:
    - {
        role: "sa-ci-e2e-headless",
        options_install_selenium: true,

        # optional browsers
        browser_chromium: true,
        browser_firefox: true,
        browser_google_chrome: true
      }
```

Advanced:

```YAML

  roles:
    - {
        role: "sa-ci-e2e-headless",
        # optional java install (selenium server needs a Java 11+ runtime)
        option_install_java: true,

        # optional browsers
        browser_chromium: true,
        browser_firefox: true,
        browser_google_chrome: true,

        # optional nodejs
        option_nodejs_install_with_nvm: true,
        nvm_version: "0.42.0",
        nodejs_version: "26",

        option_nodejs_link_globally: false,
        option_integrate_w_bash: false,
        option_integrate_w_zsh: false,

        # optional selenium (pinned GitHub release)
        options_install_selenium: true,
        selenium_version: "4.55.0"
      }

```

Note: selenium server runs as a systemd service on systemd hosts (skipped
inside `docker_test` molecule containers); xvfb likewise gets a systemd unit.
On alpine (openrc) both are installed as packages without service units.

Usage with ansible galaxy workflow
----------------------------------

If you installed the sa-ci-e2e-headless role using the command

`
   ansible-galaxy install softasap.sa-ci-e2e-headless
`

the role will be available in the folder library/softasap.sa-ci-e2e-headless
Please adjust the path accordingly.

```YAML

     - {
         role: "softasap.sa-ci-e2e-headless"
       }

```

Standalone box provisioning
---------------------------

`box-example/` contains the env-driven provisioning template for a standalone
box: `init_galaxy.sh` pulls the role from galaxy (`requirements.yml`),
`provision_box.sh` runs `box.yml` over plain `ansible-playbook` against
`REMOTE_HOST` (credentials via `BOX_USER`/`BOX_DEPLOY_PASS` environment
variables), and `bootstrap.sh` / `bootstrap_mac.sh` set up python3 + ansible
on the control machine.

Development / testing
---------------------

The test environment is Poetry-based (`pyproject.toml` + `poetry.lock`):

```bash
make init                     # poetry install
make molecule-docker          # docker scenario (CI suite)
make molecule-libvirt         # libvirt scenario (ubuntu2404/debian13/rocky9/alpine319)
make molecule-libvirt-converge
```

Molecule verify includes functional acceptance: a real headless chromium
render round-trips a control-side payload, and the pinned selenium jar is
booted and polled via `/status` (ready + version match).

Copyright and license
---------------------


Code licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) or the [MIT License] (http://opensource.org/licenses/MIT).

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)

Join gitter discussion channel at [Gitter](https://gitter.im/softasap)

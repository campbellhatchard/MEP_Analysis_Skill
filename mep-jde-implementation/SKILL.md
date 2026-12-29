---
name: mep-jde-implementation
description: Implement the DSI / Cloud Inventory JD Edwards EnterpriseOne base apps (F2 framework, JDE and license plate apps) on the Mobile Enterprise Platform. Use for a JDE discovery session or guided configuration questionnaire, a jde-config-answers JSON file to apply, installing the JDE base packages, registering JDE tables and functions, or working out why a JDE app will not publish.
---

# MEP JD Edwards implementation

Take a JDE prospect or customer from discovery questions to configured, published apps. Built on base app release 2026.2.003 with F2 v3.9 on MEP 26.2. For reading app logic or general MEP work, use the `mep-developer` skill.

## Ground rules
- Confirm the tenant host **and** environment (Dev, Stage, Production) before the first write. Permission for one sandbox does not cover another tenant or instance.
- Never type, ask for or store passwords, user IDs or keys. The answer file lists them under `enteredByAdministrator`; an administrator types them in.
- Settings that are not environment-specific change every environment, Production included. Say so before saving them outside a sandbox.
- Check `references/known-issues.md` before promising what a setting does.
- Separate what was read from the logic from what was seen running.
- Keep customer names, answers and hosts out of this skill.

## Stages

| Stage | Do | Done when |
|---|---|---|
| 1. Prepare | Check the prerequisites in `references/prerequisites.md` | Each has an owner and a state |
| 2. Discover | Run `assets/jde-guided-configuration.html` with the customer | Answer file downloaded, open items listed |
| 3. Install | Follow `references/install.md` | Item counts match the manifests |
| 4. Configure | Apply the answer file: `references/apply-answers.md` | Every value read back equal |
| 5. Register | Register only what the chosen apps need: `references/registration.md` | Nothing in the list is missing |
| 6. Publish and test | `references/publish-and-test.md` | Each chosen app publishes and passes its test on real JDE data |

Stages 2 to 4 do not need a JDE system. Stages 5 and 6 do. Start the connection request on day one, because it is the long lead item.

## Running discovery
- The page works offline in a browser and stores nothing on a server. Pick the apps first; only matching questions appear.
- Leave "Show consultant notes" off while sharing the screen.
- Have a JDE analyst present, or send ahead the questions on program versions, statuses, document types and reason codes.
- "Not sure" is a valid answer and becomes an open item. Needs the apps do not cover are recorded as development requests, not promises.

## A new release
1. Run `scripts/read_packages.py` on the release bundles, and again on the single-app packages.
2. Run `builder/prepare.py`, then `builder/validate.py`. It reports settings that vanished, changed options and changed defaults, and lists settings no question covers.
3. Trace new or changed settings with `mep-developer/scripts/mep_config_usage.js` before writing questions about them.
4. Edit `builder/qbank.py` and `builder/apps.py`, then run `builder/make.py`. Update `references/known-issues.md` and `references/registration.md`.

## Not yet proven
Registering tables and functions, a clean publish of a JDE app and a live JDE transaction have not been done with this skill. Treat stages 5 and 6 as a plan until the first run, then correct them here.

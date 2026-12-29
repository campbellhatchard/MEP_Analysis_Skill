# Publishing and ERP registration

## Publish
Library > click the version number in the promotion level column > Publish, or Publish with latest subitems. It covers every platform, often takes over a minute, and ends in a Publish Results dialog. Copy the text before closing it, because closing reloads the page.

Group the text with `scripts/publish_errors.py`:

| Message | Cause | Fix |
|---|---|---|
| Could not find registered table X in environment E | Table not registered in E | Register it |
| Failed to get function call definition [F] | Function not registered in E | Register it through the connector |
| A field name was specified for an item that does not support fields | Usually follows from the missing function | Fix the function first, publish again |
| Warning: not published for AIM because of a CallForm item | Forms cannot run headless | Expected for screen apps |
| Anything else | Possible app or version fault | Investigate |

Errors may be listed for one platform only. Expect to publish more than once.

## Registration prerequisites
Packages do not carry registrations. Each environment needs its own:
1. Connector licence with quantity above 0.
2. Connector set up with host, port and environment, plus a gateway if the ERP is on a private network. An administrator types the credentials.
3. Database connection string that can see the tables (Develop > Table Registration > Register New Table asks for it first).
4. Tables registered, then functions registered through the connector.
5. Vendor-supplied ERP objects installed in the ERP itself. Registration does not create them.

Work out the full list from the installed logic with `scripts/mep_dependencies.js` (`depLoad`, then `depFor(appId)`), so registration is done once, not error by error. Its list for a test app matched that app's publish errors exactly.

**Checked:** the error messages, and that table registration starts from a connection string. **Not yet checked:** registering tables and functions against a live ERP and publishing cleanly afterwards.

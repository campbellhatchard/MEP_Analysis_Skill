# Publish and test

1. Publish `_F2_App` first. It needs no JDE objects, so a failure here is a platform problem. It gave 2 harmless warnings in 26.2.
2. Publish `_JDE_Base_F2_Inv_Inquiry`, the smallest read-only test of tables and functions.
3. Copy the results text and run `scripts/publish_errors.py`. Without registrations, inventory inquiry gives 53 errors from 7 tables (F0006, F4100, F4101, F4102, F41001, F41021, F4108) and 2 functions (GetQuantityAvailable, FormatLocation).
4. Publish the rest of the chosen apps, then run each on a device with JDE data.

Test each answer that changed behaviour, not just the happy path: the limit on over-receipt, the lot date checks, the branch prompt, the partial receipt option. Check the result in JDE as well as on the device. Start with a read-only app, then one transaction that can be reversed.

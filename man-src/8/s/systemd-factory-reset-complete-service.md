---
title: "systemd-factory-reset-complete.service(8)"
name: "systemd-factory-reset-complete-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-factory-reset-complete-service/"
description: "systemd-factory-reset, systemd-factory-reset-request.service, systemd-factory-reset-complete.service, systemd-factory-reset.socket, systemd-factory-reset@.service – Request or complete a factory reset operation, or query current factory reset mode"
---

<p>systemd-factory-reset, systemd-factory-reset-request.service, systemd-factory-reset-complete.service, systemd-factory-reset.socket, systemd-factory-reset@.service – Request or complete a factory reset operation, or query current factory reset mode</p> <h2>SYNOPSIS</h2>
<p>/usr/lib/systemd/systemd-factory-reset</p><p>systemd-factory-reset-request.service</p><p>systemd-factory-reset-complete.service</p><p>systemd-factory-reset.socket</p><p>systemd-factory-reset@.service</p><h2>DESCRIPTION</h2>
<p>systemd-factory-reset is a tool that can query the current factory reset state, request factory request operations or complete them.</p>
<p>Some of the functionality is also available via the /run/systemd/io.systemd.FactoryReset Varlink service (implemented via the systemd-factory-reset.socket/systemd-factory-reset@.service units).</p>
<p>See <b>Factory Reset</b>[1] for an overview of the factory reset logic.</p> <h2>COMMANDS</h2>
<p>The /usr/lib/systemd/systemd-factory-reset executable may also be invoked from the command line, taking one of the following command arguments:</p>
<p><b>status</b></p>
<p>Report current factory reset state. Reports one of &quot;unsupported&quot; (if the OS does not support a factory reset logic), &quot;unspecified&quot; (if no factory reset was requested, but it wasn't turned off explicitly either), &quot;off&quot; (if the factory reset logic was explicitly turned off via the kernel command line option), &quot;on&quot; (if the factory reset is currently enabled and executed), &quot;complete&quot; (if the factory reset logic ran during the current boot but is complete now), &quot;pending&quot; (if a factory reset has been requested for the next boot).</p><p>Returns with an exit status of 0 if the factory reset mechanism is currently not in effect, 10 if a factory reset is currently being executed, or 11 if it is pending for the next boot.</p>
<p>Added in version 258.</p> <p><b>request</b></p>
<p>Request a factory reset operation to be executed on next boot.</p><p>Note that this is a relatively low-level operation. The primary interface for requesting a factory reset operation is by starting the factory-reset.target unit.</p>
<p>This sets the <i>FactoryResetRequest</i> EFI variable, see below.</p>
<p>This operation is executed when the systemd-factory-reset-request.service unit is started (which is typically one of the services hooked into and ordered before factory-reset.target).</p>
<p>Added in version 258.</p> <p><b>cancel</b></p>
<p>Cancel any previously requested (but not yet executed) factory reset operation.</p><p>Added in version 258.</p> <p><b>complete</b></p>
<p>Mark an ongoing factory reset operation as complete.</p><p>This operation is executed when the systemd-factory-reset-complete.service unit is started (which is typically one of the services hooked into and ordered after factory-reset-now.target).</p>
<p>Added in version 258.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--retrigger</b></p>
<p>When used with the <b>complete</b> command retriggers all block devices, which might result in auto-discovered devices being usable that previously weren't because the factory reset logic was in place.</p><p>Added in version 258.</p> <p><b>--quiet</b>, <b>-q</b></p>
<p>Suppresses the state output of <b>status</b>, but still sets the exit status as documented.</p><p>Added in version 258.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EFI VARIABLES</h2>
<p>The following EFI variable is set and read by <b>systemd-factory-reset</b>, under the vendor UUID &quot;8cf2644b-4b0b-428f-9387-6d876050dc67&quot;, for communication between this boot and the next.</p>
<p><i>FactoryResetRequest</i></p>
<p>Set whenever a factory reset is requested from the next boot, deleted once the factory reset is complete. Contains JSON data describing the requesting OS, in order to avoid confusion in multi-boot systems.</p><p>Added in version 258.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-factory-reset-generator</b>(8), <b>systemd.special</b>(7), <b>Factory Reset</b>[1]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Factory Reset</dd>
</dl>
<p>https://systemd.io/FACTORY_RESET</p>

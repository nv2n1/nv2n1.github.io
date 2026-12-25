---
title: "upsdrvctl(8)"
name: "upsdrvctl"
section: "8"
letter: "u"
url: "/docs/linux/man/8-upsdrvctl/"
description: "upsdrvctl – Network UPS Tools driver controller"
---

<p>upsdrvctl – Network UPS Tools driver controller</p> <h2>SYNOPSIS</h2>
<p>upsdrvctl -h</p><p>upsdrvctl [OPTIONS] {start | stop | shutdown | status} [ups]</p><p>upsdrvctl [OPTIONS] {list | -l} [ups]</p><p>upsdrvctl [OPTIONS] -c COMMAND [ups]</p><h2>DESCRIPTION</h2>
<p><b>upsdrvctl</b> provides a uniform interface for controlling your UPS drivers. You should use upsdrvctl command instead of direct calls to the drivers whenever possible.</p>
<p>When used properly, upsdrvctl lets you maintain identical startup scripts across multiple systems with different UPS configurations.</p>

<p><br/>
<b>Warning</b></p><p>For operating systems with service management frameworks, such as Solaris/illumos SMF or Linux systemd, the <b>upsdrvsvcctl</b>(8) may be a better choice.</p>
<p>In fact, service instances prepared by <b>nut-driver-enumerator</b>(8) based on contents of your <b>ups.conf</b>(5) file and automatically maintained by the respective framework can conflict with manual execution of drivers. In this case, upsdrvctl would emit a warning in NUT builds with that capability (can be silenced by exporting a NUT_QUIET_INIT_NDE_WARNING environment variable with any value).</p>
 <p>You may be required to stop service units (if used) and run driver programs directly rather than via upsdrvctl for troubleshooting, e.g. to facilitate debug log collection or test any custom builds of drivers without conflict with a normally running packaged instance.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Display the help text.</p>
<p><b>-r</b> <i>directory</i></p>
<p>If starting a driver, this value will direct it to <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) into <i>directory</i>. This can be useful when securing systems.</p><p>This may be set in the <b>ups.conf</b>(5) with the chroot directive in the global section.</p> <p><b>-t</b></p>
<p>Enable testing mode. This also enables debug mode. Testing mode makes upsdrvctl display the actions it would execute without actually doing them. Use this to test out your configuration without actually doing anything to your UPS drivers.</p><p>This may be helpful when defining the sdorder directive in your <b>ups.conf</b>(5) section for the device.</p> <p><b>-u</b> <i>username</i></p>
<p>If starting a driver, this value will direct it to <b><a href="/docs/linux/man/2-setuid/">setuid</a></b>(2) to the user id associated with <i>username</i>.</p><p>If the driver is started as <i>root</i> without specifying this value, it will use the username that was compiled into the binary. This defaults to <i>nobody</i> (if not otherwise configured), which is far from ideal.</p>
<p>This may be set in <b>ups.conf</b>(5) with the user directive in the global section.</p> <p><b>-D</b></p>
<p>Raise the debug level. Use this multiple times for additional details.</p><p>Note that this does not preclude the upsdrvctl tool from exiting after its job is done (however an explicit <b>-F</b> option does).</p>
<p>Also note that this option alone modifies the debug verbosity of the tool, but not of the drivers it launches. See the additional <b>-d</b> option for that.</p> <p><b>-d</b></p>
<p>Pass the selected debug level from upsdrvctl to launched drivers.</p><p>Note that by default for NUT daemons, enabled debugging means running in foreground mode; you can specify <b>-B</b> additionally to avoid that.</p> <p><b>-F</b></p>
<p>Driver will run in the foreground (not fork away from the upsdrvctl process), regardless of debugging settings. It would also keep the tool program itself foregrounded with driver daemons running as its children (in case of a single driver startup, it would not even fork).</p><p>It would also not wait for drivers to complete initialization, so upsdrvctl will warn about such situations.</p>
<p>Specify twice (-FF or -F -F) to save the driver PID file even in this mode (not saved by default when staying in foreground).</p> <p><b>-B</b></p>
<p>Drivers will run in the background, regardless of debugging settings, as set by <b>-D</b> and passed-through by <b>-d</b> options.</p>
<p><b>-l</b></p>
<p>Alias for list command.</p> <h2>COMMANDS</h2>
<p>upsdrvctl supports three active commands — start, stop and shutdown. It also supports passing requests to running drivers using -c COMMAND syntax, similar to that in some other daemons. A couple of helper commands are also available — list and status.</p>
<p>They all can take an optional argument which is a UPS name from <b>ups.conf</b>(5). Without that argument, they operate on every UPS that is currently configured.</p>

<p><br/>
<b>Note</b></p><p>upsdrvctl can not manage devices not listed in ups.conf (such as test drivers started with -s TMP option).</p>
 <p><b>start</b></p>
<p>Start the UPS driver(s). In case of failure to start within <i>maxstartdelay</i> time-frame, further attempts may be executed by using the <i>maxretry</i> and <i>retrydelay</i> values. Conversely, the <i>nowait</i> global option can be used, especially to speed up parallel start of many drivers.</p><p>See <b>ups.conf</b>(5) about these options. Built-in defaults are: <i>maxstartdelay=75</i> (sec), <i>maxretry=1</i> (meaning one attempt at starting), <i>retrydelay=5</i> (sec).</p> <p><b>stop</b></p>
<p>Stop the UPS driver(s). This does not send commands to the UPS.</p>
<p><b>shutdown</b></p>
<p>Command the UPS driver(s) to run their shutdown sequence. This assumes that the driver is no longer running, and starts a fresh instance via drivername -k. It is intended to be used as the last step in system shutdown, after the filesystems are no longer mounted <i>rw</i>. Drivers are stopped according to their sdorder value — see <b>ups.conf</b>(5).</p>

<p><br/>
<b>Warning</b></p><p>This will probably power off your computers, so don’t play around with this option. Only use it when your systems are prepared to lose power.</p>
 
<p><br/>
<b>Note</b></p><p>Refer to <b>ups.conf</b>(5) for using the <b>nowait</b> parameter. It can be overridden by NUT_IGNORE_NOWAIT environment variable (e.g. used to work around certain issues with systemd otherwise).</p>
 <p><b>list</b></p>
<p>Without a further argument, report all currently known device configuration names to stdout, one per line. With an argument, also try to report that name, but exit with an error code if that name is not known.</p>

<p><br/>
<b>Note</b></p><p>The tool would exit with an error if ups.conf file is not found, readable, or does not define any device sections (whose names are reported here and managed in other commands).</p>
 
<p><br/>
<b>Note</b></p><p>The tool name and NUT version banner line is also printed to stdout before any other processing. This can be suppressed by NUT_QUIET_INIT_BANNER environment variable (exported by caller and empty or &quot;true&quot;):</p>
  <pre>:; NUT_QUIET_INIT_BANNER=true upsdrvctl list
dummy
UPS1
UPS2</pre> <p><b>status</b></p>
<p>Similar to list, but reports more information — also the driver name, the PID if it is running, and result of a signal probe to check it is responding. The NUT_QUIET_INIT_BANNER suppression can be helpful for scripted parsing. If there is anything to print (at least one device is known), the first line of status report would be the heading with column names:</p> <pre>:; NUT_QUIET_INIT_BANNER=true upsdrvctl status
UPSNAME              UPSDRV  RUNNING PF_PID  S_RESPONSIVE    S_PID   S_STATUS
dummy             dummy-ups  N/A     -3      NOT_RESPONSIVE  N/A
eco650           usbhid-ups  RUNNING 3559207 RESPONSIVE      3559207 &quot;OL&quot;
UPS2              dummy-ups  RUNNING 31455   RESPONSIVE      31455   &quot;OL BOOST&quot;</pre> <p>Values are TAB-separated, but UPSNAME and UPSDRV may be padded by spaces on the right and on the left respectively. Any complex string values would be encased in double-quotes.</p>
<p>Fields reported (PF_* = according to PID file, if any; S_* = via socket protocol):</p>
<p><b>UPSNAME</b></p>
<p>driver section configuration name</p>
<p><b>UPSDRV</b></p>
<p>driver program name per ups.conf</p>
<p><b>RUNNING</b></p>
<p>RUNNING if PF_PID or S_PID is valid, STOPPED if at least one PID value was parsed but none was found running with a correct program name; N/A if no PID file/socket reply or failed to parse. First the PID file is consulted, but it may be absent either due to command-line parameters of daemons, or due to platform (WIN32). If no PID value was found and confirmed this way, we fall back to checking the PID reported via protocol (if available and different).</p>
<p><b>PF_PID</b></p>
<p>PID of driver according to PID file (if any), or some negative values upon errors (as defined in common.c) including an absent PID file, invalid contents, or unsupported platform for this mechanism (e.g. WIN32)</p>
<p><b>S_RESPONSIVE</b></p>
<p>RESPONSIVE if PING/PONG during socket protocol session setup succeeded; NOT_RESPONSIVE otherwise</p>
<p><b>S_PID</b></p>
<p>PID of driver according to GETPID active query, or N/A if the query failed</p>
<p><b>S_STATUS</b></p>
<p>Quoted value of ups.status variable</p>
<p>This mode does not discover drivers that are not in ups.conf (e.g. started manually for experiments with many -x CLI options).</p> <p><b>-c</b> <i>command</i></p>
<p>Send <i>command</i> to the background process as a signal. Valid commands are:</p><p><b>dump</b></p>
<p>tell the driver(s) to dump currently known state information to their stdout (if attached anywhere)</p>
<p><b>reload</b></p>
<p>reread configuration files, ignoring modified settings which can not be applied &quot;on the fly&quot;</p>
<p><b>reload-or-error</b></p>
<p>reread configuration files, ignoring but counting changed values which require a driver restart (can not be changed on the fly), and return a success/fail code based on that count, so the caller can decide the fate of the currently running driver instance</p>
<p><b>reload-or-exit</b></p>
<p>reread configuration files, exiting the old driver process if it encounters modified settings which can not be applied &quot;on the fly&quot; (so caller like systemd can launch another copy of the driver)</p>
<p><b>exit</b></p>
<p>tell the currently running driver instance to just exit (so an external caller like the new driver instance, or the systemd or SMF frameworks would start another copy)</p> <p>If the upsdrvctl was launched to remain in memory and manage NUT driver processes, it can receive supported signals and pass them to those drivers.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>NUT_DEBUG_LEVEL</b> sets default debug verbosity if no <b>-D</b> arguments were provided on command line, but does not request that the daemon runs in foreground mode.</p>
<p><b>NUT_CONFPATH</b> is the path name of the directory that contains ups.conf and other configuration files. If this variable is not set, <b>upsdrvctl</b> (and the drivers) use a built-in default, which is often /usr/local/ups/etc.</p>
<p><b>NUT_ALTPIDPATH</b> is the path name of the directory in which <b>upsd</b> and drivers store .pid files. If this variable is not set, <b>upsd</b> and drivers use either <b>NUT_STATEPATH</b> if set, or ALTPIDPATH if set, or otherwise the built-in default <b>STATEPATH</b>.</p> <h2>DIAGNOSTICS</h2>
<p>upsdrvctl will return a nonzero exit code if it encounters an error while performing the desired operation. This will also happen if a driver takes longer than the <i>maxstartdelay</i> period to enter the background.</p> <h2>SEE ALSO</h2>
<p><b>upsdrvsvcctl</b>(8), <b>nut-driver-enumerator</b>(8), <b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8), <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8), <b>ups.conf</b>(5)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

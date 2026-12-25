---
title: "upsdrvsvcctl(8)"
name: "upsdrvsvcctl"
section: "8"
letter: "u"
url: "/docs/linux/man/8-upsdrvsvcctl/"
description: "upsdrvsvcctl – Network UPS Tools driver service instance controller"
---

<p>upsdrvsvcctl – Network UPS Tools driver service instance controller</p> <h2>SYNOPSIS</h2>
<p>upsdrvsvcctl -h</p><p>upsdrvsvcctl [OPTIONS] {start | stop | status} [ups]</p><h2>DESCRIPTION</h2>
<p><b>upsdrvsvcctl</b> provides a uniform interface for controlling your UPS drivers wrapped into service instances on platforms which support that (currently this covers Linux distributions with systemd and systems derived from Solaris 10 codebase, including proprietary Sun/Oracle Solaris and numerous open-source illumos distributions with SMF). It may be not installed in packaging for other operating systems.</p>
<p>When used properly, upsdrvsvcctl lets you maintain identical startup scripts across multiple systems with different UPS configurations.</p>
<p>The goal of this solution is to allow the services of <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) data server to start up even if some of the power devices are currently not accessible, and for NUT drivers to be automatically restarted by the system in case of problems (driver bug, startup failure). It also allows for faster startup of systems which monitor several devices, by letting each driver to start in parallel with others and as soon as the required subsystem for the specific driver’s media is available, i.e. not with a sequential loop like was done previously.</p>
<p>Independent service instances for each NUT driver also allow one to configure further dependencies, such as that networking must be available for SNMP and similar drivers (but is not needed for local-medium drivers such as serial or USB).</p>
<p>The old monolithic &quot;all or nothing&quot; solution requiring that all drivers must be running, which sufficed for deployments with a few UPSes, did not really work well for monitoring larger deployments. It was also not easy to strike a pre-packaged balance between early UPS protection for USB/serial home setups vs. waiting for network on larger ones.</p>
<p><b>upsdrvsvcctl</b> is a script which mimics the operation of <b><a href="/docs/linux/man/8-upsdrvctl/">upsdrvctl</a></b>(8) program (where possible) to provide similar end-user experience when manipulating drivers wrapped into service instances rather than as directly executed daemons. It relies on <b>nut-driver-enumerator</b>(8) for a large part of actual operations.</p>
<p>You should use upsdrvsvcctl instead of direct calls to the drivers and daemon-based management with <b><a href="/docs/linux/man/8-upsdrvctl/">upsdrvctl</a></b>(8) whenever possible (that is, for &quot;production&quot; use on compatible OSes). Otherwise (testing, other OSes) the upsdrvctl is a recommended option.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Display the help text, including the built-in version of the script.</p>
<p><b>-V</b></p>
<p>Display the version of NUT binaries (calling <b>upsdrvctl -V</b>), which normally should not differ much from the built-in version of the script shown in help. But with custom builds everything is possible, so it may be useful to know.</p>
<p><b>-t</b></p>
<p>Enable testing mode. Testing mode makes upsdrvsvcctl display the actions it would execute without actually doing them.</p>
<p><b>--timeout-cmd &lt;prog&gt;</b> and <b>--timeout-args &lt;arg&gt;</b></p>
<p>Service management calls will be time-limited by calling the specified program with its args. By default, if coreutils timeout is found, it would be used to limit service calls by 90 sec, to avoid/work around certain hangs that happen in some systemd version under stress.</p> <h2>OPTIONS OF UPSDRVCTL NOT (CURRENTLY) APPLICABLE TO UPSDRVSVCCTL</h2>
<p>Options like <i>-r</i>, <i>-u</i> or <i>-D</i> could be handled by properties of the service instances themselves, with this script helping to configure them (assuming proper privileges of the user who called it). This is not a &quot;production&quot; use case, though, to change such options on a configured system — so for experiments and troubleshooting, it may be better to stop the service instance and play with <b>upsdrvctl</b> directly.</p>
<p><b>-r</b> <i>directory</i></p>
<p>If starting a driver, this value will direct it to <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) into <i>directory</i>. This can be useful when securing systems.</p><p>This may be set in the <b>ups.conf</b>(5) with the chroot directive in the global section.</p> <p><b>-u</b> <i>username</i></p>
<p>If starting a driver, this value will direct it to <b><a href="/docs/linux/man/2-setuid/">setuid</a></b>(2) to the user id associated with <i>username</i>.</p><p>If the driver is started as <i>root</i> without specifying this value, it will use the username that was compiled into the binary. This defaults to <i>nobody</i> (if not otherwise configured), which is far from ideal.</p>
<p>This may be set in <b>ups.conf</b>(5) with the user directive in the global section.</p> <p><b>-D</b></p>
<p>Raise the driver debug level. Use this multiple times for additional details.</p> <h2>COMMANDS</h2>
<p><b>upsdrvsvcctl</b> supports three of the commands processed by <b>upsdrvctl</b> — start, stop and shutdown. They take an optional argument which is a UPS name from <b>ups.conf</b>(5). Without that argument, they operate on every UPS that is currently configured.</p>
<p>Note: shutdown is currently supported by stopping the driver service instances to release the potentially held ports etc., calling the <b>upsdrvctl</b> directly for issuing the shutdown command, and restarting the driver service instances to reconnect when the device comes back online.</p>
<p><b>start</b></p>
<p>Start the UPS driver(s). In case of failure, further attempts may be executed by using the <i>maxretry</i> and <i>retrydelay</i> options — see <b>ups.conf</b>(5).</p>
<p><b>stop</b></p>
<p>Stop the UPS driver(s).</p>
<p><b>status</b></p>
<p>Query run-time status of all configured devices (or one specified device). Currently defers work to <b><a href="/docs/linux/man/8-upsdrvctl/">upsdrvctl</a></b>(8), to list known device configurations and their driver daemon details (PID, responsiveness, ups.status) and to <b>nut-driver-enumerator</b>(8) to map device names to service unit instances to report their names and states in the service management framework.</p>
<p><b>upsdrvsvcctl</b> also supports further operations for troubleshooting the mapping of NUT driver section names to the service instance names (which may differ due to limitations of various systems).</p>
<p><b>list</b></p>
<p>list the currently active mapping of service instances to device sections</p>
<p><b>resync</b></p>
<p>update the mapping of service instances for NUT drivers to device section names used in <i>ups.conf</i> (register new instances, tear down obsoleted ones).</p> <h2>COMMANDS OF UPSDRVCTL NOT (CURRENTLY) APPLICABLE TO UPSDRVSVCCTL</h2>
<p><b>shutdown</b></p>
<p>Command the UPS driver(s) to run their shutdown sequence. Drivers are stopped according to their sdorder value — see <b>ups.conf</b>(5).</p>

<p><br/>
<b>Warning</b></p><p>this will probably power off your computers, so don’t play around with this option. Only use it when your systems are prepared to lose power.</p>
 
<p><br/>
<b>Note</b></p><p>refer to <b>ups.conf</b>(5) for using the <b>nowait</b> parameter. It can be overridden by NUT_IGNORE_NOWAIT environment variable (e.g. used to work around certain issues with systemd otherwise).</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p><b>NUT_CONFPATH</b> is the path name of the directory that contains upsd.conf and other configuration files. If this variable is not set, <b>upsdrvsvcctl</b> (or rather <b>nut-driver-enumerator.sh</b>) would use a built-in default, which is often /usr/local/ups/etc.</p> <h2>DIAGNOSTICS</h2>
<p>upsdrvsvcctl will return a nonzero exit code if it encounters an error while performing the desired operation. This will also happen if a driver takes longer than the <i>maxstartdelay</i> period to enter the background.</p>
<p>Any messages issued by the <b>upsdrvctl</b> program used to start the NUT drivers as part of the service instances' implementations, or by the drivers themselves, will be logged by the service management framework facilities and will not appear in your interactive terminal used to manage the driver.</p>
<p>Use upsdrvsvcctl list or upsdrvsvcctl list NUT-device to find out the service instance name for the NUT driver (section name) you are interested in. Then look up the service logs (where the outputs of the service implementation program as well as the framework messages about this service are stored), as suggested below:</p>
<p><b>Linux systemd</b></p>
<p>Messages will normally be kept in the service journal, so:</p> <pre>journalctl -lu nut-driver@instance-name</pre> <p>Note that your local system configuration may be impacted by such nuances as passing the journal data to a standard syslog server, and/or by having a small cache for locally stored journal messages (so older entries would disappear). There may also be or not be a copy of the journals stored in the persistent filesystem at all.</p> <p><b>Solaris SMF</b></p>
<p>Look for /var/svc/log/system-power-nut-driver:instance-name.log file.</p> <h2>AUTHOR</h2>
<p>Jim Klimov &lt;jimklimov+nut@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-upsdrvctl/">upsdrvctl</a></b>(8), <b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8), <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8), <b>nut-driver-enumerator</b>(8), <b>ups.conf</b>(5)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

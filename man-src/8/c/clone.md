---
title: "clone(8)"
name: "clone"
section: "8"
letter: "c"
url: "/docs/linux/man/8-clone/"
description: "clone – Clone an UPS, treating its outlet as if it were an UPS (with shutdown INSTCMD support)"
---

<p>clone – Clone an UPS, treating its outlet as if it were an UPS (with shutdown INSTCMD support)</p> <h2>SYNOPSIS</h2>
<p>clone -h</p><p>clone -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the specific features of the clone driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>DESCRIPTION</h2>
<p>This driver, which sits on top of another driver’s local UNIX socket file (or Windows named pipe), allows users to group clients to a particular outlet of a device and deal with this output as if it were a normal UPS.</p>
<p>Unlike the <b>clone-outlet</b>(8) driver, this driver represents a manageable device that can be used both for monitoring and for client computer and UPS/ePDU outlet shutdowns (it supports sending relevant instant commands during run time).</p>
<p>Unlike <b><a href="/docs/linux/man/8-dummy-ups/">dummy-ups</a></b>(8), this driver does not require a running upsd data server nor use the networked NUT protocol to talk to the &quot;real&quot; driver (which may be remote in case of dummy-ups repeater mode).</p>
<p>This driver does not create a completely new virtual device, but replaces or extends some of the original readings reported by the &quot;real&quot; driver using information from the specified outlet, and relays all other readings as they were.</p>
<p>Remote clients like upsmon can MONITOR the device entry presented by the data server with this driver (and the &quot;real&quot; driver) running and published.</p>
<p>A larger deployment with one or more lower-priority devices collected on a manageable outlet of an UPS or ePDU would likely see several drivers set up on the system actually capable of interactions with the UPS and running the NUT data server <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) (and likely powered by another outlet):</p>

<p>•a &quot;real&quot; driver talking to the UPS;</p>

<p>•a clone driver talking to the &quot;real&quot; driver and issuing outlet power-off (or power-cycle) based on relatively high thresholds for remaining battery charge and/or runtime of the actual UPS (or explicit instant commands), with such operations first setting the respective timers for the outlet on the &quot;real&quot; driver, and the &quot;FSD&quot; flag among states of the virtual UPS status;</p>

<p>•possibly a clone-outlet driver which is read-only and interprets the outlet timer values as triggers for &quot;FSD&quot; or &quot;OFF&quot; flags reported among states of the virtual UPS status.</p>
<p>With this approach, the lower-priority systems collected on such outlet would run the NUT <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) client to MONITOR the virtual UPS presented by the read-only clone-outlet driver and shut down as soon as the &quot;FSD&quot; flag is raised (fairly early, based on charge and/or runtime thresholds configured for that driver) allowing the higher-priority devices (likely including the NUT server) to enjoy a longer on-battery life.</p>
<p>The clone driver responsible for outlet power state changes would not normally be monitored directly (e.g. to avoid unfortunate direct shutdown requests from those clients), although it can be (instead of clone-outlet) in sufficiently trusted networks.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following settings:</p>
<p><b>port</b>=<i>drivername-devicename</i></p>
<p>Required. The standard NUT driver port setting, here it provides the name of the local Unix socket file (or Windows named pipe) for connection to the &quot;real&quot; device driver.</p>
<p><b>load.off</b>=<i>command</i></p>
<p>Recommended. Set the command on the &quot;real&quot; UPS driver that will be used to switch off the outlet. You need both <b>load.off</b> and <b>load.on</b> in order to power cycle the outlet. Otherwise, shutting down the clients powered by an outlet is a one way street (see IMPORTANT).</p>
<p><b>load.on</b>=<i>command</i></p>
<p>Recommended. Set the command on the &quot;real&quot; UPS driver that will be used to switch on the outlet. You need both <b>load.off</b> and <b>load.on</b> in order to power cycle the outlet. Otherwise, shutting down the clients powered by an outlet is a one way street (see IMPORTANT).</p>
<p><b>load.status</b>=<i>value</i></p>
<p>Recommended. Set the variable on the &quot;real&quot; UPS driver that will be used to indicate the outlet status (i.e. on/off). If not specified, the clone driver will attempt to keep track of the outlet status, but this is less reliable.</p>
<p><b>offdelay</b>=<i>num</i></p>
<p>Set the timer (in seconds) before the outlet is turned off after the shutdown condition (OB LB) for this outlet is met or a command to shutdown was issued. Defaults to 120 seconds.</p>
<p><b>ondelay</b>=<i>num</i></p>
<p>Set the timer (in seconds) for the outlet to switch on in case the power returns after the outlet has been switched off. Defaults to 30 seconds.</p>
<p><b>mincharge</b>=<i>value</i></p>
<p>Set the remaining battery level when the clone UPS switches to LB (percent).</p>
<p><b>minruntime</b>=<i>value</i></p>
<p>Set the remaining battery runtime when the clone UPS switches to LB (seconds).</p> <h2>IMPLEMENTATION</h2>
<p>The port specification in the <b>ups.conf</b>(5) should reference the local driver socket (or Windows named pipe) that the &quot;real&quot; UPS driver is using. For example:</p>
 <pre>  [realups]
     driver = usbhid-ups
     port = auto
  [clone-outlet-1]
     driver = clone
     port = usbhid-ups-realups
     load.on = outlet.1.load.on
     load.off = outlet.1.load.off
     load.status = outlet.1.status
     desc = &quot;Outlet 1 of the Real UPS&quot;
     [...]</pre> <p>This driver supports instant commands to initiate a forced shutdown for upsmon or similar clients which MONITOR this virtual UPS device, if the outlet status is currently <i>on</i> and no other shutdown was initiated yet (setting the virtual UPS shutdown delay timer to offdelay and issuing an FSD via ups.status):</p>

<p>•shutdown.return — power the outlet back on after ondelay;</p>

<p>•shutdown.stayoff — keep the outlet <i>off</i>.</p>
<p>Such commands are propagated to the &quot;real&quot; driver using the NUT socket protocol (using command names specified in the load.off and load.on driver configuration options), if the shutdown or start timers are set at the moment, or if the &quot;real&quot; device is not &quot;online&quot; and its known battery charge or runtime are below the configured &quot;low&quot; thresholds.</p>
<p>The outlet status is determined using the name specified by the load.status driver option if set, or is just assumed by latest completed shutdown/start operation (using unknown outlet number).</p>
<p>The driver does not support a common NUT device shutdown operation as such (clone -k just prints an error and bails out).</p>
<p>This driver also supports setting certain NUT variables at run-time:</p>

<p>•battery.charge.low — see mincharge in driver options;</p>

<p>•battery.runtime.low — see minruntime in driver options.</p>
<p>Compared to the &quot;real&quot; driver’s readings, this driver also adds (or overrides) the following data points: ups.delay.shutdown, ups.delay.start, ups.timer.shutdown and ups.timer.start. It keeps track of &quot;real&quot; driver’s values of battery.charge and battery.runtime (actual current readings) to decide on automated outlet shutdown later on.</p> <h2>IMPORTANT</h2>
<p>Unlike a real UPS, you should <b>not</b> configure a upsmon primary mode for this driver. When a <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) primary sees the OB LB flags and tells the <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) data server that it is OK to initiate the shutdown sequence, the server will latch the FSD status, and it will not be possible to restart the systems connected without restarting the upsd server.</p>
<p>This will be a problem if the power returns after the clone UPS initiated the shutdown sequence on its outlet, but returns before the real UPS begins shutting down. The solution is in the clone driver itself, that will insert the FSD flag if needed without the help of an upsmon primary.</p> <h2>CAVEATS</h2>
<p>The clone UPS will follow the status on the real UPS driver. You can only make the clone UPS shutdown earlier than the real UPS driver, not later. If the real UPS driver initiates a shutdown, the clone UPS driver will immediately follow.</p>
<p>Be aware that the commands to shutdown/restart an outlet on the real UPS drivers are not affected, so if you tell the real UPS driver to shutdown the outlet of the clone UPS driver, your clients will lose power without warning.</p>
<p>If you use service management frameworks like systemd or SMF to manage the dependencies between driver instances and other units, then you may have to set up special dependencies (e.g. with systemd &quot;drop-in&quot; snippet files) to queue your clone drivers to start after the &quot;real&quot; device drivers.</p> <h2>AUTHOR</h2>
<p>Arjen de Korte &lt;adkorte-guest@alioth.debian.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8), <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8), <b>ups.conf</b>(5), <b>clone-outlet</b>(8), <b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Dummy driver:</h3>
<p>The &quot;repeater&quot; mode of <i>dummy-ups</i> driver is in some ways similar to the <i>clone</i> and <i>clone-outlet</i> drivers, by relaying information from a locally or remotely running &quot;real&quot; device driver (and NUT data server).</p>
<p><b><a href="/docs/linux/man/8-dummy-ups/">dummy-ups</a></b>(8)</p> <h3>Internet Resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

---
title: "clone-outlet(8)"
name: "clone-outlet"
section: "8"
letter: "c"
url: "/docs/linux/man/8-clone-outlet/"
description: "clone-outlet – Clone an UPS, treating its outlet as if it were an UPS (monitoring only)"
---

<p>clone-outlet – Clone an UPS, treating its outlet as if it were an UPS (monitoring only)</p> <h2>SYNOPSIS</h2>
<p>clone-outlet -h</p><p>clone-outlet -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the specific features of the clone-outlet driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>DESCRIPTION</h2>
<p>This driver, which sits on top of another driver’s local UNIX socket file (or Windows named pipe), allows users to group clients to a particular outlet of a device and deal with this output as if it were a normal UPS.</p>
<p>Unlike the <b><a href="/docs/linux/man/8-clone/">clone</a></b>(8) driver or <b><a href="/docs/linux/man/8-dummy-ups/">dummy-ups</a></b>(8) driver running in repeater mode, this driver represents a read-only device for monitoring and shutdowns (it does not accept setting any values or sending instant commands during run time).</p>
<p>Unlike <b><a href="/docs/linux/man/8-dummy-ups/">dummy-ups</a></b>(8) generally, this driver does not require a running upsd data server nor use the networked NUT protocol to talk to the &quot;real&quot; driver (which may be remote in case of dummy-ups repeater mode).</p>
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
<p>Required. The standard NUT driver port setting, here it provides the name of the local Unix socket (or named Windows pipe) for connection to the &quot;real&quot; driver.</p>
<p><b>prefix</b>=<i>outlet.N</i></p>
<p>Required. Specify the outlet prefix as known on the original driver. The subset of data points reported by the &quot;real&quot; UPS driver for the actual device on this prefix would be reported as data points of the virtual UPS maintained by this driver.</p> <h2>IMPLEMENTATION</h2>
<p>The port specification in the <b>ups.conf</b>(5) should reference the local driver socket (or Windows named pipe) that the &quot;real&quot; UPS driver is using. For example:</p>
 <pre>  [realups]
     driver = usbhid-ups
     port = auto
  [clone-outlet-1]
     driver = clone-outlet
     port = usbhid-ups-realups
     prefix = outlet.1
     desc = &quot;Outlet 1 of the Real UPS&quot;
     [...]</pre> <p>The driver internally interprets &quot;real&quot; driver’s information about shutdown delay and shutdown timer, whole UPS status and this outlet’s status, and relays other data points as they were.</p>
<p>If the outlet supports and reports a delayed power-off, the virtual UPS would issue an FSD via ups.status for its clients to shut down safely.</p>
<p>In more detail:</p>
<p>Given the (required) prefix value such as outlet.1, the driver would specifically keep track of &lt;prefix&gt;.status, &lt;prefix&gt;.delay.shutdown, and &lt;prefix&gt;.timer.shutdown data points reported by the &quot;real&quot; driver. Numeric values of the *.shutdown readings would be noted by this driver, and the boolean outlet status (&quot;off&quot; or otherwise) will be remembered. These values will also be re-published by this driver &quot;as is&quot;.</p>
<p>The ups.status from the &quot;real&quot; driver would be remembered, but not re-published by this driver immediately. Instead, it would be published during regular &quot;update info&quot; loop cycles either:</p>

<p>•with the &quot;OFF&quot; state added (if &lt;prefix&gt;.status indicates the outlet is &quot;off&quot;),</p>

<p>•or with the &quot;FSD&quot; state prepended (if &lt;prefix&gt;.timer.shutdown is non-negative and does not exceed the &lt;prefix&gt;.delay.shutdown value),</p>

<p>•or &quot;as is&quot; if the outlet power state is &quot;not critical&quot;.</p> <h2>IMPORTANT</h2>
<p>Unlike a real UPS, you should <b>not</b> configure a upsmon primary mode for this driver. When a <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) primary sees the OB LB flags and tells the <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) server it is OK to initiate the shutdown sequence, the server will latch the FSD status, and it will not be possible to restart the systems connected without restarting the upsd server.</p>
<p>This will be a problem if the power returns after the clone UPS initiated the shutdown sequence on its outlet, but returns before the real UPS begins shutting down. The solution is in the clone driver, that will insert the FSD flag if needed without the help of an upsmon primary.</p> <h2>CAVEATS</h2>
<p>The clone UPS will follow the status on the real UPS driver. You can only make the clone UPS shutdown earlier than the real UPS driver, not later. If the real UPS driver initiates a shutdown, the clone-outlet UPS driver will immediately follow.</p>
<p>Be aware that the commands to shutdown/restart an outlet on the real UPS drivers are not affected, so if you tell the real UPS driver to shutdown the outlet of the clone UPS driver immediately, your clients will lose power without warning. A delayed outlet power-off should propagate as FSD, and the delay should be sufficiently long to allow for client shutdowns.</p>
<p>If you use service management frameworks like systemd or SMF to manage the dependencies between driver instances and other units, then you may have to set up special dependencies (e.g. with systemd &quot;drop-in&quot; snippet files) to queue your clone drivers to start after the &quot;real&quot; device drivers.</p> <h2>AUTHOR</h2>
<p>Arjen de Korte &lt;adkorte-guest@alioth.debian.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8), <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8), <b>ups.conf</b>(5), <b><a href="/docs/linux/man/8-clone/">clone</a></b>(8), <b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Dummy driver:</h3>
<p>The &quot;repeater&quot; mode of <i>dummy-ups</i> driver is in some ways similar to the <i>clone</i> and <i>clone-outlet</i> drivers, by relaying information from a locally or remotely running &quot;real&quot; device driver (and NUT data server).</p>
<p><b><a href="/docs/linux/man/8-dummy-ups/">dummy-ups</a></b>(8)</p> <h3>Internet Resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

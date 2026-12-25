---
title: "upsc(8)"
name: "upsc"
section: "8"
letter: "u"
url: "/docs/linux/man/8-upsc/"
description: "upsc – Lightweight read-only NUT client"
---

<p>upsc – Lightweight read-only NUT client</p> <h2>SYNOPSIS</h2>
<p>upsc -l | -L [host]</p><p>upsc ups [variable]</p><p>upsc -c ups</p><h2>DESCRIPTION</h2>
<p><b>upsc</b> is provided as a quick way to poll the status of a UPS server. It can be used inside shell scripts and other programs that need UPS data but don’t want to include the full interface.</p> <h2>OPTIONS</h2>
<p><b>-l</b> <i>host</i></p>
<p>List all UPS names configured at <i>host</i>, one name per line. The hostname defaults to &quot;localhost&quot;. You may optionally add a colon and a port number.</p>
<p><b>-L</b> <i>host</i></p>
<p>As above, list all UPS names configured at <i>host</i>, including their description provided by the remote <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) from its <b>ups.conf</b>(5). The hostname defaults to &quot;localhost&quot;. You may optionally add a colon and a port number to override the default port.</p>
<p><b>-c</b> <i>ups</i></p>
<p>Lists each client connected on <i>ups</i>, one name per line.</p>
<p><i>ups</i></p>
<p>Display the status of that UPS. The format for this option is <i>upsname[@hostname[:port]]</i>. The default hostname is &quot;localhost&quot;.</p>
<p><i>variable</i></p>
<p>Display the value of this variable only. By default, upsc retrieves the list of variables from the server and then displays the value for each. This option may be useful in shell scripts to save an additional pipe into grep.</p> <h2>COMMON OPTIONS</h2>
<p><b>-h</b></p>
<p>Show the command-line help message.</p>
<p><b>-V</b></p>
<p>Show NUT version banner. More details may be available if you also export NUT_DEBUG_LEVEL=1 or greater verbosity level.</p>
<p><b>-W</b> <i>secs</i></p>
<p>Set the timeout for initial network connections (by default they are indefinitely non-blocking, or until the system interrupts the attempt). Overrides the optional NUT_DEFAULT_CONNECT_TIMEOUT environment variable.</p> <h2>EXAMPLES</h2>
<p>To list all variables on an UPS named &quot;myups&quot; on a host called &quot;mybox&quot;, with <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) running on port <i>1234</i>:</p>
 <pre>:; upsc myups@mybox:1234
battery.charge: 100.0
battery.voltage: 13.9
battery.voltage.nominal: 13.6
. . .</pre> <p>To list the UPSes configured on this system, along with their descriptions:</p>
 <pre>:; upsc -L
apc: Back-UPS 500
ppro2: Patriot Pro II</pre> <p>To retrieve the status for all UPSes connected to mybox, using Bourne-shell syntax:</p>
 <pre>:; for UPS in `upsc -l mybox:1234`; do
    upsc $UPS ups.status
done</pre> <p>To list clients connected on &quot;myups&quot;:</p>
 <pre>:; upsc -c myups
127.0.0.1
::1
192.168.1.2</pre> <h2>SCRIPTED MODE</h2>
<p>If you run this program inside a shell script or similar to get the list of devices and variables, you should only consider using output from stdout, not stderr.</p> <h2>DIAGNOSTICS</h2>
<p>upsc will either print a list of UPS names, a list of all supported variables and their values on the UPS, or an error message. If you do receive an error, make sure you have specified a valid UPS on the command line, that <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) is really running on the other host, and that no firewalls are blocking you.</p> <h2>HISTORY</h2>
<p>Earlier versions of this program used the <i>upsfetch</i> library and UDP sockets to talk to upsd. This version of upsc uses the new <i>upsclient</i> library, which only talks TCP. This is why <i>upsct</i> no longer exists.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-upslog/">upslog</a></b>(8), <b>ups.conf</b>(5), <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

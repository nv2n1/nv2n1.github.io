---
title: "w1find(1)"
name: "w1find"
section: "1"
letter: "w"
url: "/docs/linux/man/1-w1find/"
description: "w1find – Find 1-Wire weather sensors"
---

<p>w1find – Find 1-Wire weather sensors</p> <h2>SYNOPSIS</h2>
<pre><code>w1find DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>w1find searches for and displays sensors for the w1retap(1) package.</p> <h2>OPTIONS</h2>
<p><i>DEVICE</i></p>
<p>Interface device, the DEVICE can be serial DS2480 adaptor or a USB DS2490-1 adaptor. Use the serial device node (eg /dev/ttyS0 or /dev/ttyUSB0) for serial or use DS2490-1 to use libusb for a USB adaptor.</p> <h2>EXAMPLE</h2>
<p>•$ w1find /dev/ttyUSBS0</p>

<p>•$ w1find DS2490-1</p> <h2>SIGNALS</h2>
<p>The w1retap daemon accepts three signals. SIGUSR1 causes it to read all the sensors immediately. SIGUSR2 causes it to print the current configuration. SIGHUP causes it to re-read the configuration.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Returns 0 on success</p>
<p><b>1</b></p>
<p>Returns 1 on failure</p> <h2>SEE ALSO</h2>
<p>w1retap(1), w1sensors(1)</p> <h2>RESOURCES</h2>
<p>•/usr/share/doc/w1retap-doc/w1retap.odt</p>

<p>•http://www.zen35309.zen.co.uk/wx/tech.html</p> <h2>AUTHOR</h2>
<p>This manual page was written by Thomas Stewart &lt;thomas@stewarts.org.uk&gt; for the Debian GNU/Linux system (but may be used by others). Permission is granted to modify and distribute this manpage under the terms of GNU General Public Licence version 2 or (at your opinion) any later version.</p>

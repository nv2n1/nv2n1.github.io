---
title: "w1retap(1)"
name: "w1retap"
section: "1"
letter: "w"
url: "/docs/linux/man/1-w1retap/"
description: "w1retap – Data logger for 1-Wire weather sensors"
---

<p>w1retap – Data logger for 1-Wire weather sensors</p> <h2>SYNOPSIS</h2>
<pre><code>w1retap [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The w1retap package reads weather sensors on a 1-Wire bus and data logs the retrieved data to the configured databases or files. It supports a number of different 1-Wire host bus adapters and 1-Wire sensors designed by Dallas Semiconductor Corp (now Maxim Integrated) and compatible sensors including those from AAG Electrónica and other hobby sensors.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show help options</p>
<p><b>-w, --wait</b></p>
<p>At startup, wait until next interval</p>
<p><b>-1, --once-only</b></p>
<p>Read once and exit</p>
<p><b>-R, --release-interface</b></p>
<p>Release the 1Wire interface between reads</p>
<p><b>-d, --daemonise</b></p>
<p>Daemonise (background) application</p>
<p><b>-T, --no-tmp-log</b></p>
<p>Disables /var/lib/w1retap/.w1retap.dat logging</p>
<p><b>-l, --tmp-log-name</b>=<i>FILE</i></p>
<p>Names logging file (/var/lib/w1retap/.w1retap.dat)</p>
<p><b>-i, --interface</b>=<i>DEVICE</i></p>
<p>Interface device, the DEVICE can be serial DS2480 adaptor or a USB DS2490-1 adaptor. Use the serial device node (eg /dev/ttyS0 or /dev/ttyUSB0) for serial or use DS2490-1 to use libusb for a USB adaptor.</p>
<p><b>-t, --cycle-time</b>=<i>SECS</i></p>
<p>Time (secs) between device readings</p>
<p><b>-N, --dont-read</b></p>
<p>Don’t read sensors (for debugging)</p>
<p><b>-v, --verbose</b></p>
<p>Verbose messages</p>
<p><b>-o, --vane-offset</b>=<i>VAL</i></p>
<p>Value for N for weather vane (0-15)</p>
<p><b>-V, --version</b></p>
<p>Display version number (and exit)</p>
<p><b>-s, --simulate</b></p>
<p>Simulate readings (for testing, not yet implemented)</p>
<p><b>-u, --use-utc</b></p>
<p>Store dates as UTC (vice localtime)</p>
<p><b>-r, --report-log</b>=<i>FILE</i></p>
<p>Report log file</p> <h2>EXAMPLE</h2>
<p>•$ w1retap -l -i /dev/ttyUSBS0 -v</p> <h2>SIGNALS</h2>
<p>The w1retap daemon accepts three signals. SIGUSR1 causes it to read all the sensors immediately. SIGUSR2 causes it to print the current configuration. SIGHUP causes it to re-read the configuration.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Returns 0 on success or failure</p> <h2>SEE ALSO</h2>
<p>w1find(1), w1sensors(1)</p> <h2>RESOURCES</h2>
<p>•/usr/share/doc/w1retap-doc/w1retap.odt</p>

<p>•http://www.zen35309.zen.co.uk/wx/tech.html</p> <h2>AUTHOR</h2>
<p>This manual page was written by Thomas Stewart &lt;thomas@stewarts.org.uk&gt; for the Debian GNU/Linux system (but may be used by others). Permission is granted to modify and distribute this manpage under the terms of GNU General Public Licence version 2 or (at your opinion) any later version.</p>

---

title: "modemtest(1)"
name: "modemtest"
section: "1"
letter: "m"
url: "/docs/linux/man/1-modemtest/"
description: "modemtest – Tool to examining your modem through Perl's Device::SerialPort"
---

<p>modemtest – Tool to examining your modem through Perl's Device::SerialPort</p> <h2>SYNOPSIS</h2>
<p>modemtest [OPTS] [DEVICE [BAUD [DATA [PARITY [STOP [FLOW]]]]]]</p><pre><code> DEVICE    Device to use as a serial port (default: "/dev/modem")
 BAUD      Serial speed to use            (default: 9600)
 DATA      Number of databits to use      (default: 8)
 PARITY    Type of parity to use          (default: "none")
 STOP      Number of stop bits to use     (default: 1)
 FLOW      Kind of flow control to use    (default: "none")
 -h, --help           Help report
     --skip-status    Skip modem status bit tests
     --hide-possible  Don't show all possible settings</code></pre><h2>DESCRIPTION</h2>
<p>Some systems, serial ports, and modem behave in strange ways. To test the capabilities of Perl's Device::SerialPort, this tool queries the system settings for the given DEVICE, and attempts to set up the port and send the initialization string &quot;ATE1&quot; to the modem, reporting the results seen.</p> <h2>SEE ALSO</h2>
<p><b>Device::SerialPort</b>(3)</p>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Kees Cook &lt;kees@outflux.net&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2000-2004 by Kees Cook &lt;kees@outflux.net&gt;.</p>
<p>This program is free software; you may redistribute it and/or modify it under the same terms ans Perl itself.</p>

---
title: "dlt-logstorage-ctrl(1)"
name: "dlt-logstorage-ctrl"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlt-logstorage-ctrl/"
description: "dlt-logstorage-ctrl – Trigger DLT Daemon to start/stop using an offline logstorage device"
---

<p><b>dlt-logstorage-ctrl</b> - Trigger DLT Daemon to start/stop using an offline logstorage device</p> <h2>SYNOPSIS</h2>
<pre><code>dlt-logstorage-ctrl [-h] [-c ctype] [-p path] [-e ecu] [-p&lt;prop&gt;] [-t timeout] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>Send a trigger to DLT Daemon to connect/disconnect a certain offline logstorage device</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Display a short help text.</dd> 
<dt>-c</dt> 
<dd>Specify connection type: connect = 1, disconnect = 0.</dd> 
<dt>-d</dt> 
<dd>Run as daemon: prop = use proprietary handler</dd> 
<dt>-p</dt> 
<dd>Mount point path.</dd> 
<dt>-e</dt> 
<dd>Specify the ECU ID. Default is: ECU1.</dd> 
<dt>-t</dt> 
<dd>Specify connection timeout. Default is: 10s.</dd> 
<dt>-S</dt> 
<dd>Send message with serial header (Default: Without serial header)</dd> 
<dt>-R</dt> 
<dd>Enable resync serial header</dd>
</dl> <h2>EXAMPLES</h2>
<p>Activate the offline logstorage device mounted on /mnt/dltlog <b>dlt-logstorage-ctrl -c 1 -p /mnt/dltlog</b></p>
<p>Deactivate the offline logstorage device mounted on /mnt/dltlog <b>dlt-logstorage-ctrl -c 0 -p /mnt/dltlog</b></p>
<p>Run logstorage control application as daemon listen to udev events <b>dlt-logstorage-ctrl -d</b></p> <h2>EXIT STATUS</h2>
<p>Non zero is returned in case of failure.</p> <h2>AUTHOR</h2>
<p>Christoph Lipka (clipka (at) jp.adit-jv (dot) com), Syed Hameed (shameed (at) jp.adit-jv (dot) com)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2015 Advanced Driver Information Technology, Bosch and DENSO. License MPL-2.0: Mozilla Public License version 2.0 <a href="http://mozilla.org/MPL/2.0/">http://mozilla.org/MPL/2.0/</a>.</p> <h2>BUGS</h2>
<p>See Github issue: <a href="https://github.com/COVESA/dlt-daemon/issues">https://github.com/COVESA/dlt-daemon/issues</a></p> <h2>SEE ALSO</h2>
<p><b>dlt-daemon(1)</b></p>

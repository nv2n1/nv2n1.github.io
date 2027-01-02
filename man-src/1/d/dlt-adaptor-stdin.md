---
title: "dlt-adaptor-stdin(1)"
name: "dlt-adaptor-stdin"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlt-adaptor-stdin/"
description: "dlt-adaptor-stdin – Forward input from stdin to DLT Daemon"
---

<p><b>dlt-adaptor-stdin</b> - Forward input from stdin to DLT Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>dlt-adaptor-stdin [-a apid] [-c ctid] [-b] [-s] [-t timeout] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>This is a small external program for forwarding input from stdin to DLT Daemon.</p> <h3>OPTIONS</h3>
<dl> 
<dt>-a</dt> 
<dd>Set application ID to apid (default: SINA)</dd> 
<dt>-c</dt> 
<dd>Set context ID tp ctid (default: SINC)</dd> 
<dt>-b</dt> 
<dd>To flush the buffered logs while unregistering app</dd> 
<dt>-t</dt> 
<dd>Set timeout when sending messages at exit, in ms (default: 10000 = 10sec)</dd> 
<dt>-h</dt> 
<dd>Show help</dd>
</dl> <h2>EXAMPLES</h2>
<p>Forward all dmesg to DLT Daemon without discarding any messages <b>dmesg | dlt-adaptor-stdin -b -s</b></p>
<p>Send DBUS messages to DLT Daemon using the program dbus-monitor <b>dbus-monitor | dlt-adaptor-stdin</b></p> <h2>EXIT STATUS</h2>
<p>Non zero is returned in case of failure.</p> <h2>AUTHOR</h2>
<p>Saya Sugiura (ssugiura (at) jp.adit-jv (dot) com)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2019 Advanced Driver Information Technology, Bosch and DENSO. License MPL-2.0: Mozilla Public License version 2.0 http://mozilla.org/MPL/2.0/.</p> <h2>BUGS</h2>
<p>See Github issue: <a href="https://github.com/COVESA/dlt-daemon/issues">https://github.com/COVESA/dlt-daemon/issues</a></p> <h2>SEE ALSO</h2>
<p><b>dlt-daemon(1)</b></p>

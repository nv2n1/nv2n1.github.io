---
title: "dlt-adaptor-udp(1)"
name: "dlt-adaptor-udp"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlt-adaptor-udp/"
description: "dlt-adaptor-udp – Forward received UDP messages to DLT Daemon"
---

<p><b>dlt-adaptor-udp</b> - Forward received UDP messages to DLT Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>dlt-adaptor-udp [-a apid] [-c ctid] [-p] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>This is a small external program for forwarding received UDP messages to DLT Daemon.</p>
<p>This also can be used for e.g. sending syslog messages to the DLT daemon. Therefore a syslog daemon called <i>syslog-ng</i> is necessary. This syslog daemon must be configured to send the syslog messages to a specific UDP port. For configuration of this syslog daemon, see the documentation for <i>syslog-ng</i>. This tools is already integrated into <i>dlt-system</i>.</p> <h3>OPTIONS</h3>
<dl> 
<dt>-a</dt> 
<dd>Set application ID to apid (default: UDPA)</dd> 
<dt>-c</dt> 
<dd>Set context ID tp ctid (default: UDPC)</dd> 
<dt>-p</dt> 
<dd>Set receive port number for UDP messages (default: 47111)</dd> 
<dt>-h</dt> 
<dd>Show help</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Non zero is returned in case of failure.</p> <h2>AUTHOR</h2>
<p>Saya Sugiura (ssugiura (at) jp.adit-jv (dot) com)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2019 Advanced Driver Information Technology, Bosch and DENSO. License MPL-2.0: Mozilla Public License version 2.0 http://mozilla.org/MPL/2.0/.</p> <h2>BUGS</h2>
<p>See Github issue: <a href="https://github.com/COVESA/dlt-daemon/issues">https://github.com/COVESA/dlt-daemon/issues</a></p> <h2>SEE ALSO</h2>
<p><b>dlt-daemon(1)</b></p>

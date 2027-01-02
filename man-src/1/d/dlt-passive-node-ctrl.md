---
title: "dlt-passive-node-ctrl(1)"
name: "dlt-passive-node-ctrl"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlt-passive-node-ctrl/"
description: "dlt-passive-node-ctrl – Send a trigger to DLT daemon to (dis)connect a passive node or get current passive node status"
---

<p><b>dlt-passive-node-ctrl</b> - Send a trigger to DLT daemon to (dis)connect a passive node or get current passive node status</p> <h2>SYNOPSIS</h2>
<pre><code>dlt-passive-node-ctrl [-h] [-c] [-n ecu] [-s] [-t timeout] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>Send a trigger to DLT daemon to (dis)connect a passive node or get current passive node status</p> <h3>OPTIONS</h3>
<dl> 
<dt>-h</dt> 
<dd>Usage</dd> 
<dt>-c</dt> 
<dd>Connection status (1 - connect, 0 - disconnect)</dd> 
<dt>-n</dt> 
<dd>Passive Node identifier (e.g. ECU2)</dd> 
<dt>-s</dt> 
<dd>Show passive node(s) connection status</dd> 
<dt>-t</dt> 
<dd>Specify connection timeout (Default: 10s)</dd> 
<dt>-S</dt> 
<dd>Send message with serial header (Default: Without serial header)</dd> 
<dt>-R</dt> 
<dd>Enable resync serial header</dd> 
<dt>-v</dt> 
<dd>Set verbose flag (Default:0)</dd>
</dl> <h2>EXAMPLES</h2>
<p>Get status about connected passives nodes <b>dlt-passive-node-ctrl</b> <b>-s</b></p>
<p>Connect to passive node ECU2 <b>dlt-passive-node-ctrl -c 1 -n</b> <b>ECU2</b></p>
<p>Disconnect to passive node ECU2 <b>dlt-passive-node-ctrl -c 0 -n</b> <b>ECU2</b></p> <h2>EXIT STATUS</h2>
<p>Non zero is returned in case of failure.</p> <h2>AUTHOR</h2>
<p>Christoph Lipka (clipka (at) jp.adit-jv (dot) com), Syed Hameed (shameed (at) jp.adit-jv (dot) com)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2015 Advanced Driver Information Technology, Bosch and DENSO. License MPL-2.0: Mozilla Public License version 2.0 <a href="http://mozilla.org/MPL/2.0/">http://mozilla.org/MPL/2.0/</a>.</p> <h2>BUGS</h2>
<p>See Github issue: <a href="https://github.com/COVESA/dlt-daemon/issues">https://github.com/COVESA/dlt-daemon/issues</a></p> <h2>SEE ALSO</h2>
<p><b>dlt-daemon(1)</b></p>

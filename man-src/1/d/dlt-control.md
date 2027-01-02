---
title: "dlt-control(1)"
name: "dlt-control"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlt-control/"
description: "dlt-control – Send control messages to DLT Daemon"
---

<p><b>dlt-control</b> - Send control messages to DLT Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>dlt-control [-v] [-h] [-S] [-R] [-y] [-b baudrate] [-e ecuid] [-a id] [-c id] [-s id] [-m message] [-x message] [-t milliseconds] [-l level] [-r tracestatus] [-d loglevel] [-f tracestatus] [-i enable] [-o] [-g] [-j] [-u] [-p port] hostname/serial_device_name</code></pre><h2>DESCRIPTION</h2>
<p>Send control messages to DLT Daemon. This is useful when there is no client (e.g. DLT Viewer) available. It supports several control messages including: - Setting log level/trace level - Setting default log level/default trace level - Enable timing packets - Store configuration - Reset to factory default - Get logging information</p>
<p><b>Note</b> Use -u option instead of hostname/serial_device_name if Unix Socket is used. See example for detail.</p> <h3>OPTIONS</h3>
<dl> 
<dt>-v</dt> 
<dd>Verbose mode</dd> 
<dt>-h</dt> 
<dd>Usage</dd> 
<dt>-S</dt> 
<dd>Send message with serial header (Default: Without serial header)</dd> 
<dt>-R</dt> 
<dd>Enable resync serial header</dd> 
<dt>-y</dt> 
<dd>Serial device mode</dd> 
<dt>-b</dt> 
<dd>Serial device baudrate (Default: 115200)</dd> 
<dt>-e</dt> 
<dd>Set ECU ID (Default: RECV)</dd> 
<dt>-a</dt> 
<dd>Control message application id</dd> 
<dt>-c</dt> 
<dd>Control message context id</dd> 
<dt>-s</dt> 
<dd>Control message injection service id</dd> 
<dt>-m</dt> 
<dd>Control message injection in ASCII</dd> 
<dt>-x</dt> 
<dd>Control message injection in Hex e.g. `ad 01 24 ef'</dd> 
<dt>-t</dt> 
<dd>Timeout to terminate application (Default:1000)</dd>
</dl>
<p>-l</p>
<dl> 
 
<dd> <pre>Set the log level (0=off - 6=verbose, default= -1)
supported options:
  -l level -a apid -c ctid
  -l level -a abc* (set level for all ctxts of apps name starts with abc)
  -l level -a apid (set level for all ctxts of this app)
  -l level -c xyz* (set level for all ctxts whose name starts with xyz)
  -l level -c ctid (set level for the particular ctxt)
  -l level (set level for all the registered contexts)
    </pre> </dd>
</dl>
<dl> 
<dt>-r</dt> 
<dd>Set the trace status (0=off - 1=on, default=255) supported options: -r tracestatus -a apid -c ctid -r tracestatus -a abc* (set status for all ctxts of apps name starts with abc) -r tracestatus -a apid (set status for all ctxts of this app) -r tracestatus -c xyz* (set status for all ctxts whose name starts with xyz) -r tracestatus -c ctid (set status for the particular ctxt) -r tracestatus (set status for all the registered contexts)</dd> 
<dt>-d</dt> 
<dd>Set the default log level (0=off - 5=verbose)</dd> 
<dt>-f</dt> 
<dd>Set the default trace status (0=off - 1=on)</dd> 
<dt>-i</dt> 
<dd>Enable timing packets (0=off - 1=on)</dd> 
<dt>-o</dt> 
<dd>Store configuration</dd> 
<dt>-g</dt> 
<dd>Reset to factory default</dd> 
<dt>-j</dt> 
<dd>Get log info</dd> 
<dt>-u</dt> 
<dd>unix port</dd> 
<dt>-p</dt> 
<dd>Port for TCP communication (Default: 3490).</dd>
</dl> <h2>EXAMPLES</h2>
<p>Change log level of application “APP1” to DEBUG with unix port <b>dlt-control -a APP1 -l 5 -u</b></p>
<p>Change log level of application “APP1” and context “CON1” to ERROR <b>dlt-control -a APP1 -c CON1 -l 2 localhost</b></p>
<p>Get logging information of current running applications with unix port (IPC: Unix Socket) <b>dlt-control -j -u</b></p>
<p>Get logging information of current running applications (IPC:FIFO) <b>dlt-control -j localhost</b></p> <h2>EXIT STATUS</h2>
<p>Non zero is returned in case of failure.</p> <h2>AUTHOR</h2>
<p>Saya Sugiura (ssugiura (at) jp.adit-jv (dot) com)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2019 Advanced Driver Information Technology, Bosch and DENSO. License MPL-2.0: Mozilla Public License version 2.0 http://mozilla.org/MPL/2.0/.</p> <h2>BUGS</h2>
<p>See Github issue: <a href="https://github.com/COVESA/dlt-daemon/issues">https://github.com/COVESA/dlt-daemon/issues</a></p> <h2>SEE ALSO</h2>
<p><b>dlt-daemon(1)</b></p>

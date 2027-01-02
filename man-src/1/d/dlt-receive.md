---
title: "dlt-receive(1)"
name: "dlt-receive"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlt-receive/"
description: "dlt-receive – Console based client for DLT Logging"
---

<p><b>dlt-receive</b> - Console based client for DLT Logging</p> <h2>SYNOPSIS</h2>
<pre><code>dlt-receive [-h] [-a] [-x] [-m] [-s] [-o filename] [-c limit] [-v] [-y] [-b baudrate] [-e ecuid] [-f filterfile] [-j filterfile] [-p port] hostname/serial_device_name</code></pre><h2>DESCRIPTION</h2>
<p>Receive DLT messages from DLT daemon and print or store the messages.</p> <h3>OPTIONS</h3>
<dl> 
<dt>-h</dt> 
<dd>Display a short help text.</dd> 
<dt>-a</dt> 
<dd>Print DLT file; payload as ASCII.</dd> 
<dt>-x</dt> 
<dd>Print DLT file; payload as hex.</dd> 
<dt>-m</dt> 
<dd>Print DLT file; payload as hex and ASCII.</dd> 
<dt>-s</dt> 
<dd>Print DLT file; only headers.</dd> 
<dt>-o</dt> 
<dd>Output messages in new DLT file.</dd> 
<dt>-c</dt> 
<dd>Set limit when storing messages in file. When limit is reached, a new file is opened. Use K,M,G as suffix to specify kilo-, mega-, giga-bytes respectively, e.g. 1M for one megabyte (Default: unlimited).</dd> 
<dt>-v</dt> 
<dd>Verbose mode.</dd> 
<dt>-S</dt> 
<dd>Send message with serial header (Default: Without serial header)</dd> 
<dt>-R</dt> 
<dd>Enable resync serial header</dd> 
<dt>-y</dt> 
<dd>Serial device mode.</dd> 
<dt>-b</dt> 
<dd>Serial device baudrate (Default: 115200).</dd> 
<dt>-e</dt> 
<dd>Set ECU ID (Default: RECV).</dd> 
<dt>-f</dt> 
<dd>Enable filtering of messages. Takes a space separated filter file (see Space separated filter file).</dd> 
<dt>-j</dt> 
<dd>Enable extended filtering of messages. Takes a json filter file (Json filter file).</dd> 
<dt>-p</dt> 
<dd>Port for UDP and TCP communication (Default: 3490). # EXAMPLES</dd>
</dl>
<p>Print received message headers received from a dlt-daemon running on localhost:: <b>dlt-receive -s localhost</b></p>
<p>Print received message headers received from a serila interface:: <b>dlt-receive -s -y /dev/ttySO</b></p>
<p>Store received message headers from a dlt-daemon to a log file called log.dlt and filter them for e.g. Application ID ABCD and Context ID EFGH (Write:ABCD EFGH as single line to a file called filter.txt):: <b>dlt-receive -s -o log.dlt -f filter.txt localhost</b></p>
<p>Store incoming messages in file(s) and restrict file sizes to 1 megabyte. If limit is reached, log.dlt will be renamed into log.0.dlt, log.1.dlt, ... No files will be overwritten in this mode:: <b>dlt-receive -o</b> <b>log.dlt -c 1M localhost</b></p> <h3>Space separated filter file</h3>
<p>File that defines multiple filters. Can be used as argument for -f option. With this it’s only possible to filter messages depending on their Application ID and/or Context ID. The syntax is: first AppID and optional a CtxID behind it, with a space in between. Each line defines a filter and the maximum number of filters is 30. CtxID can be wildcard: “—-” (compatible) or “*” (new updated).</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>DLTD INTM
QSYM ----
TEST *
    </pre> </dd>
</dl> <h3>Json filter file</h3>
<p>Only available, when builded with cmake option WITH_EXTENDED_FILTERING.</p>
<p>File that defines multiple filters. Can be used as argument for -j option. With this it’s also possible to filter messages depending on their Application ID, Context ID, log level and payload size. The following example shows the syntax. Names of the filters can be customized, but not more than 15 characters long. The maximum number of filters is also 30.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>{
&quot;filter1&quot;: {
    &quot;AppId&quot;: &quot;LOG&quot;,
    &quot;ContextId&quot;: &quot;TEST&quot;,
    &quot;LogLevel&quot;: &quot;3&quot;
    },
&quot;filter2&quot;: {
    &quot;AppId&quot;: &quot;app&quot;,
    &quot;LogLevel&quot;: &quot;4&quot;
    },
&quot;filter3&quot;: {
    &quot;AppId&quot;: &quot;app2&quot;,
    &quot;ContextId&quot;: &quot;con2&quot;,
    &quot;PayloadMin&quot;: &quot;20&quot;,
    &quot;PayloadMax&quot;: &quot;50&quot;
    }
}
    </pre> </dd>
</dl> <h2>EXIT STATUS</h2>
<p>Non zero is returned in case of failure.</p> <h2>NOTES</h2>
<p>Be aware that dlt-receive will never delete any files. Instead, it creates a new file.</p> <h2>AUTHOR</h2>
<p>Alexander Wenzel (alexander.aw.wenzel (at) bmw (dot) de)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2015 BMW AG. License MPL-2.0: Mozilla Public License version 2.0 <a href="http://mozilla.org/MPL/2.0/">http://mozilla.org/MPL/2.0/</a>.</p> <h2>BUGS</h2>
<p>See Github issue: <a href="https://github.com/COVESA/dlt-daemon/issues">https://github.com/COVESA/dlt-daemon/issues</a></p> <h2>SEE ALSO</h2>
<p><b>dlt-daemon(1)</b></p>

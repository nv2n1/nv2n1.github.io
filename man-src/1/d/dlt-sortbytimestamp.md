---
title: "dlt-sortbytimestamp(1)"
name: "dlt-sortbytimestamp"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlt-sortbytimestamp/"
description: "dlt-sortbytimestamp – Re-order DLT Logging files according to message creation time and timestamp."
---

<p><b>dlt-sortbytimestamp</b> - Re-order DLT Logging files according to message creation time and timestamp.</p> <h2>SYNOPSIS</h2>
<pre><code>dlt-sortbytimestamp [-h] [-v] [-c] [-f filterfile] [-b number] [-e number] dltfile_in dltfile_out</code></pre><h2>DESCRIPTION</h2>
<p>By default messages in DLT files are ordered according to the time the logger received them. This can unhelpful when tracing a sequence of events on a busy multi-threaded/multi-core system, because thread pre-emption combined with multiple processes attempting to log messages simultaneously means that the order in which the messages are received may vary significantly from the order in which they were created.</p>
<p><i>dlt-sortbytimestamp</i> is able to re-order a DLT input file’s messages according both their creation time and timestamp, and writes them to an output DLT file.</p> <h2>NOTE</h2>
<p>Use the *-b* and/or *-e* options to specify a range of messages within a single reboot cycle and all will be well.</p>
<p>Hint: use <i>dlt-viewer</i> to ascertain the endpoints of the range in question.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Display a short help text.</dd> 
<dt>-v</dt> 
<dd>Verbose mode. Repeat to give more information.</dd> 
<dt>-c</dt> 
<dd>Count number of messages.</dd> 
<dt>-f</dt> 
<dd>Enable filtering of messages. Incompatible with range options.</dd> 
<dt>-b</dt> 
<dd>First message to be handled. Zero based index.</dd> 
<dt>-e</dt> 
<dd>Last message to be handled. Zero based index.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Sort an entire file by message timestamp: <b>dlt-sortbytimestamp</b> <b>input.dlt output.dlt</b></p>
<p>Sort a specific range, e.g. from message 1,000,000 to message 1,500,000 from a file called input.dlt and store the result in a file called output.dlt: <b>dlt-sortbytimestamp -b 1000000 -e 1500000 input.dlt</b> <b>output.dlt</b></p> <h2>EXIT STATUS</h2>
<p>Non zero is returned in case of failure.</p> <h2>AUTHOR</h2>
<p>Jonathan Sambrook (jonathan.sambrook (at) codethink (dot) co (dot) uk) Alexander Wenzel (alexander.aw.wenzel (at) bmw (dot) de)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2018 Codethink Ltd. Copyright (C) 2015 BMW AG. License MPL-2.0: Mozilla Public License version 2.0 <a href="http://mozilla.org/MPL/2.0/">http://mozilla.org/MPL/2.0/</a>.</p> <h2>BUGS</h2>
<p>See Github issue: <a href="https://github.com/COVESA/dlt-daemon/issues">https://github.com/COVESA/dlt-daemon/issues</a></p> <h2>SEE ALSO</h2>
<p><b>dlt-daemon(1)</b>, <b>dlt-convert(1)</b></p>

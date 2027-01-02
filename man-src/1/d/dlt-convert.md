---
title: "dlt-convert(1)"
name: "dlt-convert"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlt-convert/"
description: "dlt-convert – Convert DLT Logging files into ASCII"
---

<p><b>dlt-convert</b> - Convert DLT Logging files into ASCII</p> <h2>SYNOPSIS</h2>
<pre><code>dlt-convert [-h] [-a] [-x] [-m] [-s] [-t] [-o filename] [-v] [-c] [-f filterfile] [-b number] [-e number] [-w] file1 [file2] [file3]</code></pre><h2>DESCRIPTION</h2>
<p>Read DLT files, print DLT messages as ASCII and store the messages again. Use Ranges and Output file to cut DLT files. Use two files and Output file to join DLT files.</p> <h3>OPTIONS</h3>
<dl> 
<dt>-h</dt> 
<dd>Display a short help text.</dd> 
<dt>-a</dt> 
<dd>Print DLT file; payload as ASCII.</dd> 
<dt>-x</dt> 
<dd>Print DLT file; payload as hex.</dd> 
<dt>-m</dt> 
<dd>Print DLT file; payload as hex and ASCII.</dd>
</dl>
<p>-s Print DLT file; only headers.</p>
<dl> 
<dt>-o</dt> 
<dd>Output messages in new DLT file.</dd> 
<dt>-v</dt> 
<dd>Verbose mode.</dd> 
<dt>-c</dt> 
<dd>Count number of messages.</dd> 
<dt>-f</dt> 
<dd>Enable filtering of messages.</dd> 
<dt>-b</dt> 
<dd>First messages to be handled.</dd> 
<dt>-e</dt> 
<dd>Last message to be handled.</dd> 
<dt>-w</dt> 
<dd>Follow dlt file while file is increasing.</dd> 
<dt>-t</dt> 
<dd>Handling the compressed input files (tar.gz).</dd>
</dl> <h2>EXAMPLES</h2>
<p>Convert DLT file into ASCII: <b>dlt-convert -a mylog.dlt</b></p>
<p>Cut a specific range, e.g. from message 1 to message 3 from a file called log.dlt and store the result to a file called newlog.dlt: <b>dlt-convert -b 1 -e 3 -o newlog.dlt log.dlt</b></p>
<p>Paste two dlt files log1.dlt and log2.dlt to a new file called newlog.dlt: <b>dlt-convert -o newlog.dlt log1.dlt log2.dlt</b></p>
<p>Handle the compressed input files and join inputs into a new file called newlog.dlt: <b>dlt-convert -t -o newlog.dlt log1.dlt</b> <b>compressed_log2.tar.gz</b></p> <h2>EXIT STATUS</h2>
<p>Non zero is returned in case of failure.</p> <h2>AUTHOR</h2>
<p>Alexander Wenzel (alexander.aw.wenzel (at) bmw (dot) de)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2015 BMW AG. License MPL-2.0: Mozilla Public License version 2.0 <a href="http://mozilla.org/MPL/2.0/">http://mozilla.org/MPL/2.0/</a>.</p> <h2>BUGS</h2>
<p>See Github issue: <a href="https://github.com/COVESA/dlt-daemon/issues">https://github.com/COVESA/dlt-daemon/issues</a></p> <h2>SEE ALSO</h2>
<p><b>dlt-daemon(1)</b></p>

---
title: "chirp_status(1)"
name: "chirp_status"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chirp_status/"
description: "chirp_status – get current status of a one or more Chirp server(s)"
---

<p><b>chirp_status</b> - get current status of a one or more Chirp server(s)</p>
 <h2>SYNOPSIS</h2>
<pre><code>chirp_status [options] &lt;nane&gt; &lt;value&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>chirp_status</b> is a tool for checking status of Chirp server(s).</p>
<p><b>chirp_status</b> can look up Chirp server(s) using type, name, port, owner and version.</p>
<p><b>chirp_status</b> by default lists type, name, port, owner, version, total and available storage of Chirp server(s)</p>
<p>When using chirp_status with long form option (-l), it lists additional information such as average load, available memory, operating system, up time, etc...</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> --where=<i>&lt;expr&gt;</i></b></dt> 
<dd>Show only servers matching this expression.</dd> 
<dt><b> -c,--catalog=<i>&lt;host&gt;</i></b></dt> 
<dd>Query the catalog on this host.</dd> 
<dt><b> -A,--server-space=<i>&lt;size&gt;</i></b></dt> 
<dd>Only show servers with this space available. (example: -A 100MB).</dd> 
<dt><b> --server-project=<i>&lt;name&gt;</i></b></dt> 
<dd>Only servers with this project name.</dd> 
<dt><b> -t,--timeout=<i>&lt;time&gt;</i></b></dt> 
<dd>Timeout.</dd> 
<dt><b> -s,--brief</b></dt> 
<dd>Short output.</dd> 
<dt><b> -l,--verbose</b></dt> 
<dd>Long output.</dd> 
<dt><b> -T,--totals</b></dt> 
<dd>Totals output.</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Show program version.</dd> 
<dt><b> -d,--debug=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable debugging for this subsystem.</dd> 
<dt><b> -o,--debug-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Write debugging output to this file. By default, debugging is sent to stderr (&quot;:stderr&quot;). You may specify logs to be sent to stdout (&quot;:stdout&quot;) instead.</dd> 
<dt><b> -O,--debug-rotate-max=<i>&lt;bytes&gt;</i></b></dt> 
<dd>Rotate file once it reaches this size.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show help text.   </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>

<dl> 
<dt>•</dt> 
<dd>CHIRP_CLIENT_TICKETS Comma delimited list of tickets to authenticate with (same as -i).   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To show status of all available Chirp servers using <b>chirp_status</b>:</p>

<dl> 
 
<dd> <pre>% chirp_status</pre> </dd>
</dl>
<p>To show status of a particular Chirp server:</p>

<dl> 
 
<dd> <pre>% chirp_status --where 'name==&quot;server1.somewhere.edu&quot;'</pre> </dd>
</dl>
<p>To show status of Chirp servers which belong to a particular owner:</p>

<dl> 
 
<dd> <pre>% chirp_status --where 'owner==&quot;fred&quot;'</pre> </dd>
</dl>
<p>To show all details in JSON format:</p>

<dl> 
 
<dd> <pre>% chirp_status --long</pre> </dd>
</dl>
<p>To show aggregate status of all Chirp servers using <b>chirp_status</b>:</p>

<dl> 
 
<dd> <pre>% chirp_status -T</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Chirp User Manual</b></li> <li><b>chirp(1)</b> <b>chirp_status(1)</b> <b>chirp_fuse(1)</b> <b>chirp_get(1)</b> <b>chirp_put(1)</b> <b>chirp_stream_files(1)</b> <b>chirp_distribute(1)</b> <b>chirp_benchmark(1)</b> <b>chirp_server(1)</b>    </li>
</ul>

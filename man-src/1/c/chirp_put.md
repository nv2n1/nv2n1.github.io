---
title: "chirp_put(1)"
name: "chirp_put"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chirp_put/"
description: "chirp_put – copy a single file from local machine to a Chirp server"
---

<p><b>chirp_put</b> - copy a single file from local machine to a Chirp server</p>
 <h2>SYNOPSIS</h2>
<pre><code>chirp_put [options] &lt;localfile&gt; &lt;hostname[:port]&gt; &lt;remotefile&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>chirp_put</b> is a tool for copying a single file from local storage to a Chirp server.</p>
<p><b>chirp_put</b> is a quick and simple way to copy a single local file <i>&lt;localfile&gt;</i> to a remote file given <i>&lt;hostname[:port]&gt;</i> <i>&lt;path&gt;</i></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -a,--auth=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable authentication mode: unix, hostname, address, ticket, kerberos, or globus.</dd> 
<dt><b> -d,--debug=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable debugging for this subsystem.</dd> 
<dt><b> -b,--block-size=<i>&lt;size&gt;</i></b></dt> 
<dd>Set transfer buffer size. (default is 65536 bytes).</dd> 
<dt><b> -f,--follow</b></dt> 
<dd>Follow input file like tail -f.</dd> 
<dt><b> -i,--tickets=<i>&lt;files&gt;</i></b></dt> 
<dd>Comma-delimited list of tickets to use for authentication.</dd> 
<dt><b> -t,--timeout=<i>&lt;time&gt;</i></b></dt> 
<dd>Timeout for failure. (default is 3600s)</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Show program version.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show help text.   </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>

<dl> 
<dt>•</dt> 
<dd>CHIRP_CLIENT_TICKETS Comma delimited list of tickets to authenticate with (same as -i).   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To copy a single local file using <b>chirp_put</b>:</p>

<dl> 
 
<dd> <pre>% chirp_put /tmp/mydata.dat server1.somewhere.edu /mydata/mydata.dat</pre> </dd>
</dl>
<p>When copying big data files that take longer than 3600s to copy, using <b>chirp_put</b> with option -t time to make sure <b>chirp_put</b> have enough time to finish:</p>

<dl> 
 
<dd> <pre>% chirp_put -t 36000 /tmp/mybigdata.dat server1.somewhere.edu /mydata/mybigdata.dat</pre> </dd>
</dl>

 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Chirp User Manual</b></li> <li><b>chirp(1)</b> <b>chirp_status(1)</b> <b>chirp_fuse(1)</b> <b>chirp_get(1)</b> <b>chirp_put(1)</b> <b>chirp_stream_files(1)</b> <b>chirp_distribute(1)</b> <b>chirp_benchmark(1)</b> <b>chirp_server(1)</b>    </li>
</ul>

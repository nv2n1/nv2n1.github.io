---
title: "chirp_get(1)"
name: "chirp_get"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chirp_get/"
description: "chirp_get – get a single file from a Chirp server to local machine"
---

<p><b>chirp_get</b> - get a single file from a Chirp server to local machine</p>
 <h2>SYNOPSIS</h2>
<pre><code>chirp_get [options] &lt;hostname[:port]&gt; &lt;remotefile&gt; &lt;localfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>chirp_get</b> is a tool for copying a single file from a Chirp server to local storage.</p>
<p><b>chirp_get</b> is a quick and simple way to copy a remote file given <i>&lt;hostname[:port]&gt;</i> <i>&lt;path&gt;</i> and write it to a local file <i>&lt;localfile&gt;</i></p>
<p><b>chirp_get</b> also can stream data which can be useful in a shell pipeline.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -a,--auth=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable authentication mode: unix, hostname, address, ticket, kerberos, or globus.</dd> 
<dt><b> -d,--debug=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable debugging for this subsystem.</dd> 
<dt><b> -t,--timeout=<i>&lt;time&gt;</i></b></dt> 
<dd>Timeout for failure. (default is 3600s)</dd> 
<dt><b> -i,--tickets=<i>&lt;files&gt;</i></b></dt> 
<dd>Comma-delimited list of tickets to use for authentication.</dd> 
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
<p>To copy a single remote file using <b>chirp_get</b>:</p>

<dl> 
 
<dd> <pre>% chirp_get server1.somewhere.edu /mydata/mydata.dat /tmp/mydata.dat</pre> </dd>
</dl>
<p>To get, while at the same time, untar a single remote archive file using <b>chirp_get</b>:</p>

<dl> 
 
<dd> <pre>% chirp_get myhost.somewhere.edu /mydata/archive.tar.gz - | tar xvzf</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Chirp User Manual</b></li> <li><b>chirp(1)</b> <b>chirp_status(1)</b> <b>chirp_fuse(1)</b> <b>chirp_get(1)</b> <b>chirp_put(1)</b> <b>chirp_stream_files(1)</b> <b>chirp_distribute(1)</b> <b>chirp_benchmark(1)</b> <b>chirp_server(1)</b>    </li>
</ul>

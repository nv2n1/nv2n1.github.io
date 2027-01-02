---
title: "chirp_distribute(1)"
name: "chirp_distribute"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chirp_distribute/"
description: "chirp_distribute – copy a directory from one Chirp server to one or more Chirp server(s)."
---

<p><b>chirp_distribute</b> - copy a directory from one Chirp server to one or more Chirp server(s).</p>
 <h2>SYNOPSIS</h2>
<pre><code>chirp_distribute [options] &lt;sourcehost&gt; &lt;sourcepath&gt; &lt;host1&gt; &lt;host2&gt; &lt;host3&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p><b>chirp_distribute</b> is a tool for coping commonly used data across Chirp servers. Data is originated from a Chirp server <i>&lt;sourcehost&gt;</i> <i>&lt;sourcepath&gt;</i> and is copied to a given list of Chirp server(s) <i>&lt;host1&gt;</i> <i>&lt;host2&gt;</i> <i>&lt;host3&gt;</i>, etc ...</p>
<p><b>chirp_distribute</b> is a quick and simple way for replicating a directory from a Chirp server to many Chirp Servers by creating a spanning tree and then transferring data concurrently from host to host using third party transfer. It is faster than manually copying data using <b>parrot cp</b>, <b>chirp_put</b> or <b>chirp_third_put</b></p>
<p><b>chirp_distribute</b> also can clean up replicated data using -X option.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b> -a,--auth=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable authentication mode: unix, hostname, address, ticket, kerberos, or globus.</dd> 
<dt><b> -d,--debug=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable debugging for this subsystem.</dd> 
<dt><b> -D,--info-transfer</b></dt> 
<dd>Show detailed location, time, and performance of each transfer.</dd> 
<dt><b> -F,--failures-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Write matrix of failures to this file.</dd> 
<dt><b> -i,--tickets=<i>&lt;files&gt;</i></b></dt> 
<dd>Comma-delimited list of tickets to use for authentication.</dd> 
<dt><b> -N,--copies-max=<i>&lt;num&gt;</i></b></dt> 
<dd>Stop after this number of successful copies.</dd> 
<dt><b> -p,--jobs=<i>&lt;num&gt;</i></b></dt> 
<dd>Maximum number of processes to run at once (default=100)</dd> 
<dt><b> -R,--randomize-hosts</b></dt> 
<dd>Randomize order of target hosts given on command line.</dd> 
<dt><b> -t,--timeout=<i>&lt;time&gt;</i></b></dt> 
<dd>Timeout for for each copy. (default is 3600s)</dd> 
<dt><b> -T,--timeout-all=<i>&lt;time&gt;</i></b></dt> 
<dd>Overall timeout for entire distribution. (default is 3600).</dd> 
<dt><b> -v,--verbose</b></dt> 
<dd>Show program version.</dd> 
<dt><b> -X,--delete-target</b></dt> 
<dd>Delete data from all of the target hosts.</dd> 
<dt><b> -Y,--info-success</b></dt> 
<dd>Show confirmation of successful placements.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show help text.   </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>

<dl> 
<dt>•</dt> 
<dd>CHIRP_CLIENT_TICKETS Comma delimited list of tickets to authenticate with (same as -i).   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To copy a directory from server1 to server2, server3, server4 using <b>chirp_distribute</b>:</p>
<dl> 
 
<dd> <pre>chirp_distribute server1.somewhere.edu /mydata server2.somewhere.edu server3.somewhere.edu server4.somewhere.edu</pre> </dd>
</dl>
<p>To replicate a directory from server1 to all available Chirp server(s) in Chirp catalog using <b>chirp_distribute</b> and <b>chirp_status</b>:</p>

<dl> 
 
<dd> <pre>chirp_distribute server1.somewhere.edu /mydata `chirp_status -s`
    </pre> </dd>
</dl>
<p>To replicate a directory from server1 to all available Chirp server(s) in Chirp catalog using <b>chirp_distribute</b> and <b>chirp_status</b>. However stop when reach 100 copies with -N option:</p>
<dl> 
 
<dd> <pre>chirp_distribute -N 100 server1.somewhere.edu /mydata `chirp_status -s`
    </pre> </dd>
</dl>
<p>To clean up replicated data using <b>chirp_distribute</b> using -X option:</p>
<dl> 
 
<dd> <pre>chirp_distribute -X server1.somewhere.edu /mydata `chirp_status -s`
    </pre> </dd>
</dl>

 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Chirp User Manual</b></li> <li><b>chirp(1)</b> <b>chirp_status(1)</b> <b>chirp_fuse(1)</b> <b>chirp_get(1)</b> <b>chirp_put(1)</b> <b>chirp_stream_files(1)</b> <b>chirp_distribute(1)</b> <b>chirp_benchmark(1)</b> <b>chirp_server(1)</b>    </li>
</ul>

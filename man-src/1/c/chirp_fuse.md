---
title: "chirp_fuse(1)"
name: "chirp_fuse"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chirp_fuse/"
description: "chirp_fuse – create a FUSE mount point with virtual access to remote chirp servers"
---

<p><b>chirp_fuse</b> - create a FUSE mount point with virtual access to remote chirp servers</p>
 <h2>SYNOPSIS</h2>
<pre><code>chirp_fuse [options] &lt;mount path&gt;</code></pre><h2>DESCRIPTION</h2>
<p>You can attach to a Chirp filesystems by using the FUSE package to attach Chirp as a kernel filesystem module. Unlike <b>parrot_run(1)</b>, this requires superuser privileges to install the FUSE package, but will likely work more reliably on a larger number of programs and environments. Using FUSE allows for transparent access to a Chirp server via the local filesystem. This allows user applications to use a Chirp store unmodified.</p>

<p>Once you have installed and permissions to use FUSE, simply run chirp_fuse with the name of a directory on which the filesystem should be mounted.</p>

<p>For complete details with examples, see the Chirp User's Manual (<b>http://ccl.cse.nd.edu/software/manuals/chirp.html</b>).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -a,--auth=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable authentication mode: unix, hostname, address, ticket, kerberos, or globus.</dd> 
<dt><b> -b,--block-size=<i>&lt;bytes&gt;</i></b></dt> 
<dd>Block size for network I/O. (default is 65536s)</dd> 
<dt><b> -d,--debug=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable debugging for this subsystem.</dd> 
<dt><b> -D,--no-optimize</b></dt> 
<dd>Disable small file optimizations such as recursive delete.</dd> 
<dt><b> -f,--foreground</b></dt> 
<dd>Run in foreground for debugging.</dd> 
<dt><b> -s,--single-server=<i>&lt;hostport&gt;</i></b></dt> 
<dd>Connect only to the named host:port and hide the global namespace.</dd> 
<dt><b> -i,--tickets=<i>&lt;files&gt;</i></b></dt> 
<dd>Comma-delimited list of tickets to use for authentication.</dd> 
<dt><b> -m,--mount-option=<i>&lt;option&gt;</i></b></dt> 
<dd>Pass mount option to FUSE. Can be specified multiple times.</dd> 
<dt><b> -o,--debug-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Write debugging output to this file. By default, debugging is sent to stderr (&quot;:stderr&quot;). You may specify logs to be sent to stdout (&quot;:stdout&quot;) instead.</dd> 
<dt><b> -t,--timeout=<i>&lt;timeout&gt;</i></b></dt> 
<dd>Timeout for network operations. (default is 60s)</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Show program version.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Give help information.   </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>

<dl> 
<dt>•</dt> 
<dd>CHIRP_CLIENT_TICKETS Comma delimited list of tickets to authenticate with (same as -i).   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To create and use a FUSE mount point for access to remote chirp servers:</p>

<dl> 
 
<dd> <pre>% chirp_fuse /tmp/chirp-fuse &amp;
% cd /tmp/chirp-fuse
% ls
% cd host:port
% cat foo/bar
% exit</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Chirp User Manual</b></li> <li><b>chirp(1)</b> <b>chirp_status(1)</b> <b>chirp_fuse(1)</b> <b>chirp_get(1)</b> <b>chirp_put(1)</b> <b>chirp_stream_files(1)</b> <b>chirp_distribute(1)</b> <b>chirp_benchmark(1)</b> <b>chirp_server(1)</b>    </li>
</ul>

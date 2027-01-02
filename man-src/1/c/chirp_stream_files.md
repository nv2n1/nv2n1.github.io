---
title: "chirp_stream_files(1)"
name: "chirp_stream_files"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chirp_stream_files/"
description: "chirp_stream_files – move data to/from chirp servers in parallel"
---

<p><b>chirp_stream_files</b> - move data to/from chirp servers in parallel</p>
 <h2>SYNOPSIS</h2>
<pre><code>chirp_stream_files [options] &lt;copy|split|join&gt; &lt;localfile&gt; { &lt;hostname[:port]&gt; &lt;remotefile&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>chirp_stream_files</b> is a tool for moving data from one machine to and from many machines, with the option to split or join the file along the way. It is useful for constructing scatter-gather types of applications on top of Chirp.</p>
<p>chirp_stream_files copy duplicates a single file to multiple hosts. The <i>&lt;localfile&gt;</i> argument names a file on the local filesystem. The command will then open a connection to the following list of hosts, and stream the file to all simultaneously.</p>
<p>chirp_stream_files split divides an ASCII file up among multiple hosts. The first line of <i>&lt;localfile&gt;</i> is sent to the first host, the second line to the second, and so on, round-robin.</p>
<p>chirp_stream_files join collects multiple remote files into one. The argument <i>&lt;localfile&gt;</i> is opened for writing, and the remote files for reading. The remote files are read line-by-line and assembled round-robin into the local file.</p>
<p>In all cases, files are accessed in a streaming manner, making this particularly efficient for processing large files. A local file name of - indicates standard input or standard output, so that the command can be used in a pipeline.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b> -a,--auth=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable authentication mode: unix, hostname, address, ticket, kerberos, or globus.</dd> 
<dt><b> -b,--block-size=<i>&lt;size&gt;</i></b></dt> 
<dd>Set transfer buffer size. (default is 1048576 bytes)</dd> 
<dt><b> -d,--debug=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable debugging for this subsystem.</dd> 
<dt><b> -i,--tickes=<i>&lt;files&gt;</i></b></dt> 
<dd>Comma-delimited list of tickets to use for authentication.</dd> 
<dt><b> -t,--timeout=<i>&lt;time&gt;</i></b></dt> 
<dd>Timeout for failure. (default is 3600s)</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Show program version.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show help text.   </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>List any environment variables used or set in this section.</p>
 <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To copy the file mydata to three locations:</p>

<dl> 
 
<dd> <pre>% chirp_stream_files copy mydata server1.somewhere.edu /mydata
                                 server2.somewhere.edu /mydata
                                 server2.somewhere.edu /mydata</pre> </dd>
</dl>
<p>To split the file mydata into subsets at three locations:</p>

<dl> 
 
<dd> <pre>% chirp_stream_files split mydata server1.somewhere.edu /part1
                                  server2.somewhere.edu /part2
                                  server2.somewhere.edu /part3</pre> </dd>
</dl>
<p>To join three remote files back into one called newdata:</p>

<dl> 
 
<dd> <pre>% chirp_stream_files join newdata server1.somewhere.edu /part1
                                  server2.somewhere.edu /part2
                                  server2.somewhere.edu /part3</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Chirp User Manual</b></li> <li><b>chirp(1)</b> <b>chirp_status(1)</b> <b>chirp_fuse(1)</b> <b>chirp_get(1)</b> <b>chirp_put(1)</b> <b>chirp_stream_files(1)</b> <b>chirp_distribute(1)</b> <b>chirp_benchmark(1)</b> <b>chirp_server(1)</b>    </li>
</ul>

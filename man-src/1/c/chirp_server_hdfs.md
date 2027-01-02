---
title: "chirp_server_hdfs(1)"
name: "chirp_server_hdfs"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chirp_server_hdfs/"
description: "chirp_server_hdfs – run a chirp server with HDFS client setup"
---

<p><b>chirp_server_hdfs</b> - run a chirp server with HDFS client setup</p>
 <h2>SYNOPSIS</h2>
<pre><code>chirp_server_hdfs [options]</code></pre><h2>DESCRIPTION</h2>
<p>HDFS is the primary distributed filesystem used in the Hadoop project. chirp_server_hdfs enables running chirp_server with the proper environment variables set for using accessing HDFS. The command requires that the JAVA_HOME and HADOOP_HOME environment variables be defined. Once the environment is setup, the Chirp server will execute using HDFS as the backend filesystem for all filesystem access.</p>

<p>For complete details with examples, see the Chirp User's Manual (<b>http://ccl.cse.nd.edu/software/manuals/chirp.html</b>).</p>
 <h2>OPTIONS</h2>
<p>See <b>chirp_server(1)</b> for option listing.</p>
 <h2>ENVIRONMENT VARIABLES</h2>

<ul> <li>JAVA_HOME Location of your Java installation.</li> <li>HADOOP_HOME Location of your Hadoop installation.    </li>
</ul> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To start a Chirp server with a HDFS backend filesystem:</p>

<dl> 
 
<dd> <pre>% chirp_server_hdfs -r hdfs://host:port/foo/bar</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Chirp User Manual</b></li> <li><b>chirp(1)</b> <b>chirp_status(1)</b> <b>chirp_fuse(1)</b> <b>chirp_get(1)</b> <b>chirp_put(1)</b> <b>chirp_stream_files(1)</b> <b>chirp_distribute(1)</b> <b>chirp_benchmark(1)</b> <b>chirp_server(1)</b>    </li>
</ul>

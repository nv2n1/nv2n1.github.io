---
title: "chirp_benchmark(1)"
name: "chirp_benchmark"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chirp_benchmark/"
description: "chirp_benchmark – do micro-performance tests on a Chirp server"
---

<p><b>chirp_benchmark</b> - do micro-performance tests on a Chirp server</p>
 <h2>SYNOPSIS</h2>
<pre><code>chirp_benchmark &lt;host[:port]&gt; &lt;file&gt; &lt;loops&gt; &lt;cycles&gt; &lt;bwloops&gt;</code></pre><h2>DESCRIPTION</h2>
<p>chirp_benchmark tests a Chirp server's bandwidth and latency for various Remote Procedure Calls. The command uses a combination of RPCs that do and do not use I/O bandwidth on the backend filesystem to measure the latency. It also tests the throughput for reading and writing to the given filename with various block sizes.</p>

<p>For complete details with examples, see the Chirp User's Manual (<b>http://ccl.cse.nd.edu/software/manuals/chirp.html</b>).</p>
 <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To test a Chirp server, you may use:</p>

<dl> 
 
<dd> <pre>$ chirp_benchmark host:port foobar 10 10 10
getpid     1.0000 +/-    0.1414  usec
write1   496.3200 +/-   41.1547  usec
write8   640.0400 +/-   23.8790  usec
read1     41.0400 +/-   91.3210  usec
read8      0.9200 +/-    0.1789  usec
stat     530.2400 +/-   14.2425  usec
open    1048.1200 +/-   15.5097  usec</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Chirp User Manual</b></li> <li><b>chirp(1)</b> <b>chirp_status(1)</b> <b>chirp_fuse(1)</b> <b>chirp_get(1)</b> <b>chirp_put(1)</b> <b>chirp_stream_files(1)</b> <b>chirp_distribute(1)</b> <b>chirp_benchmark(1)</b> <b>chirp_server(1)</b>    </li>
</ul>

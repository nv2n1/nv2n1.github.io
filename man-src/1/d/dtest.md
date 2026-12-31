---

title: "dtest(1)"
name: "dtest"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dtest/"
description: "dtest – simple uDAPL send/receive and RDMA test"
---

<p>dtest – simple uDAPL send/receive and RDMA test</p>
 <h2>SYNOPSIS</h2>
<p>dtest [-P provider] [-b buf size] [-B burst count][-v] [-c] [-p] [-d] [-s]</p><p>dtest [-P provider] [-b buf size] [-B burst count][-v] [-c] [-p] [-d] [-h HOSTNAME]</p><h2>DESCRIPTION</h2>
<p>dtest is a simple test used to exercise and verify the uDAPL interfaces. At least two instantiations of the test must be run. One acts as the server and the other the client. The server side of the test, once invoked listens for connection requests, until timing out or killed. Upon receipt of a cd connection request, the connection is established, the server and client sides exchange information necessary to perform RDMA writes and reads.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-P</b>=<i>PROVIDER</i></dt> 
 
<dt>use <i>PROVIDER</i> to specify uDAPL interface using /etc/dat.conf (default ofa-v2-mlx4_0-1u)</dt> 
<dd><b>-b</b>=<i>BUFFER_SIZE</i> use buffer size <i>BUFFER_SIZE</i> for RDMA(default 64)</dd> 
<dt><b>-B</b>=<i>BURST_COUNT</i></dt> 
<dd>use busrt count <i>BURST_COUNT</i> for interations (default 10)</dd> 
<dt><b>-v</b>, verbose output(default off)</dt> 
 
<dt><b>-c</b>, use consumer notification events (default off)</dt> 
 
<dt><b>-p</b>, use polling (default wait for event)</dt> 
 
<dt><b>-d</b>, delay in seconds before close (default off)</dt> 
 
<dt><b>-s</b>, run as server (default - run as server)</dt> 
 
<dt><b>-h</b>=<i>HOSTNAME</i></dt> 
<dd>use <i>HOSTNAME</i> to specify server hostname or IP address (default - none)  </dd>
</dl> <h2>EXAMPLES</h2>
<p>dtest -P OpenIB-cma -v -s</p>

<pre>     Starts a server process with debug verbosity using provider OpenIB-cma.
</pre><p>dtest -P OpenIB-cma -h server1-ib0</p>
<pre>     Starts a client process, using OpenIB-cma provider to connect to hostname server1-ib0.
</pre> <h2>SEE ALSO</h2>
<p><b>dtestcm(1),</b> <b>dtestx(1),</b> <b>dtestsrq(1),</b> <b><a href="/docs/linux/man/1-dapltest/">dapltest</a>(1)</b></p>
 <h2>AUTHORS</h2>
<dl> 
<dt>Arlin Davis</dt> 
<dd>&lt;<i>arlin.r.davis@intel.com</i>&gt;</dd>
</dl>

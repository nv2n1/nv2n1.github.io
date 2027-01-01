---
title: "dtestx(1)"
name: "dtestx"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dtestx/"
description: "dtestx – simple uDAPL extensions test"
---

<p>dtestx – simple uDAPL extensions test</p>
 <h2>SYNOPSIS</h2>
<pre><code>dtestx [-vmpqc] [-u|-U ep num] [-P provider] [-b buf size] [ -s | -h HOSTNAME ]</code></pre><h2>DESCRIPTION</h2>
<p>dtestx is a simple test used to test extensions to the DAT API. At least two instantiations of the test must be run. One acts as the server and the other the client. The server side of the test, once invoked listens for connection requests, until timing out or killed. Upon receipt of a cd connection request, the connection is established, the server and client sides exchange information necessary to perform extensions test.</p>
<dl> 
<dt>Extensions tests are:</dt> 
<dd>1. Post rdma write with immediate data <br/> 2. Atomic compare and swap <br/> 3. Atomic fetch and add <br/> Note: In case -q is set only query test will run.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-P</b>=<i>PROVIDER</i></dt> 
<dd>use <i>PROVIDER</i> to specify uDAPL interface using /etc/dat.conf (default ofa-v2-mlx4_0-1u)</dd> 
<dt><b>-h</b>=<i>HOSTNAME</i></dt> 
<dd>use <i>HOSTNAME</i> to specify server hostname or IP address (default - none)</dd> 
<dt><b>-b</b>=<i>BUFFER_SIZE</i></dt> 
<dd>use buffer size <i>BUFFER_SIZE</i> for RDMA(default 64)</dd> 
<dt><b>-U</b>=<i>EP_COUNT</i></dt> 
<dd>use <i>EP_COUNT</i> to specify unreliable datagram test with <i>EP_COUNT</i> UD endpoints (default - none)</dd> 
<dt><b>-v</b>, verbose output(default off)</dt> 
 
<dt><b>-q</b>, query only test (default off)</dt> 
 
<dt><b>-u</b>, unreliable datagram test (default no)</dt> 
 
<dt><b>-s</b>, run as server (default - run as server)</dt> 
 
<dt><b>-c</b>, run as client (for non UD tests, -h is always client)</dt> 
 
<dt><b>-p</b>, print counters. Provide IA, EP, or EVD and call will print appropriate counters (default off)</dt> 
 
<dt><b>-m</b>, multi ep. in ud test only. receive multi messages on single EP. (default off - receive one message across multiple EPs)</dt> 

</dl> <h2>EXAMPLES</h2>
<p>dtestx -P ofa-v2-ib0 -v -s</p>

<pre>     Starts a server process with debug verbosity using provider ofa-v2-ib0.
</pre><p>dtestx -P ofa-v2-ib0 -h server1-ib0</p>
<pre>     Starts a client process, using ofa-v2-ib0 provider to connect to hostname server1-ib0.
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dtest/">dtest</a>(1),</b> <b>dtestsrq(1),</b> <b>dtestcm(1),</b> <b><a href="/docs/linux/man/1-dapltest/">dapltest</a>(1)</b></p>
 <h2>AUTHORS</h2>
<dl> 
<dt>Arlin Davis</dt> 
<dd>&lt;<i>arlin.r.davis@intel.com</i>&gt;</dd> 
<dt>Amir Hanania</dt> 
<dd>&lt;<i>amir.hanania@intel.com</i>&gt;  </dd>
</dl>

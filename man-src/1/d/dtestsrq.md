---
title: "dtestsrq(1)"
name: "dtestsrq"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dtestsrq/"
description: "dtestsrq – simple uDAPL send/receive and RDMA test with shared receive queue. (SRQ)"
---

<p>dtestsrq – simple uDAPL send/receive and RDMA test with shared receive queue. <b>(SRQ)</b></p>
 <h2>SYNOPSIS</h2>
<pre><code>dtestsrq [-vu] [-P provider] [-b buf size] [-B burst size] [-t burst num] [-c connections] [-p port] [-S 0|1] [ -s | -h HOSTNAME ]</code></pre><h2>DESCRIPTION</h2>
<p>dtestsrq is a simple test used to exercise and verify the uDAPL interfaces. At least two instantiations of the test must be run. One acts as the server and the other the client. The server side of the test, once invoked listens for connection requests, until timing out or killed. Upon receipt of a cd connection request, the connection is established, the server and client sides exchange information necessary to perform RDMA writes and reads. This test support SRQ so all the connections will share the same Rx Q.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-P</b>=<i>PROVIDER</i></dt> 
<dd>use <i>PROVIDER</i> to specify uDAPL interface using /etc/dat.conf (default ofa-v2-ib0)</dd> 
<dt><b>-h</b>=<i>HOSTNAME</i></dt> 
<dd>use <i>HOSTNAME</i> to specify server hostname or IP address (default - none)</dd> 
<dt><b>-b</b>=<i>BUFFER_SIZE</i></dt> 
<dd>use buffer size <i>BUFFER_SIZE</i> for RDMA (default 64)</dd> 
<dt><b>-B</b>=<i>BURST_SIZE</i></dt> 
<dd>use burst size <i>BURST_SIZE</i> (default 1)</dd> 
<dt><b>-t</b>=<i>BURST_COUNT</i></dt> 
<dd>use burst count <i>BURST_COUNT</i> (default 3)</dd> 
<dt><b>-p</b>=<i>PORT_NUM</i></dt> 
<dd>use port <i>PORT_NUM</i> (default 45248)</dd> 
<dt><b>-c</b>=<i>CONN_NUM</i></dt> 
<dd>establish <i>CONN_NUM</i> connections (default = 1, max = 100)</dd> 
<dt><b>-s</b>, run as server (default - run as server)</dt> 
 
<dt><b>-S</b>, use SRQ (default use SQR)</dt> 
 
<dt><b>-v</b>, verbose output(default off)</dt> 
 
<dt><b>-u</b>, run ud test (default no)</dt> 
 
<dt><b>-l</b>=<i>LID</i></dt> 
<dd>use <i>LID</i> for server lid in ucm provider (default - none)</dd> 
<dt><b>-q</b>=<i>QPN</i></dt> 
<dd>use <i>QPN</i> for server qpn in ucm provider (default - none)   </dd>
</dl> <h2>EXAMPLES</h2>
<p>dtestsrq -P ofa-v2-ib0 -s -c 10</p>

<pre>     Starts a server process with 10 connections using provider ofa-v2-ib0.
</pre><p>dtestsrq -P ofa-v2-ib0 -c 10 -h server1-ib0</p>
<pre>     Starts a client process with 10 connections, using ofa-v2-ib0 provider to connect to hostname server1-ib0.
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dtest/">dtest</a>(1),</b> <b>dtestx(1),</b> <b>dtestcm(1),</b> <b><a href="/docs/linux/man/1-dapltest/">dapltest</a>(1)</b></p>
 <h2>AUTHORS</h2>
<dl> 
<dt>Arlin Davis</dt> 
<dd>&lt;<i>arlin.r.davis@intel.com</i>&gt;</dd> 
<dt>Amir Hanania</dt> 
<dd>&lt;<i>amir.hanania@intel.com</i>&gt;</dd>
</dl>

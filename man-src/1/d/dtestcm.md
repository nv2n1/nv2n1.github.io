---
title: "dtestcm(1)"
name: "dtestcm"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dtestcm/"
description: "dtestcm – simple uDAPL test that measure setup time and connection establish time"
---

<p>dtestcm – simple uDAPL test that measure setup time and connection establish time</p>
 <h2>SYNOPSIS</h2>
<pre><code>dtestcm [-mwvu] [-P provider] [-b burst size] [-p port id] [-c connections num] [-d delay] [ -s | -h HOSTNAME ]</code></pre><h2>DESCRIPTION</h2>
<p>dtestcm is a simple test that measure setup time and how long it takes to establish one connection on AVG. At least two instantiations of the test must be run. One acts as the server and the other the client. The server side of the test, once invoked listens for connection requests, until timing out or killed. Upon receipt of a connection request, the connection is established. Upon the established of all the connections we calc AVG time.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-P</b>=<i>PROVIDER</i></dt> 
<dd>use <i>PROVIDER</i> to specify uDAPL interface using /etc/dat.conf (default ofa-v2-ib0)</dd> 
<dt><b>-h</b>=<i>HOSTNAME</i></dt> 
<dd>use <i>HOSTNAME</i> to specify server hostname or IP address (default - none)</dd> 
<dt><b>-b</b>=<i>BURST_SIZE</i></dt> 
<dd>send <i>BURST_SIZE</i> connection requests at one time (default 100)</dd> 
<dt><b>-d</b>=<i>DELAY_TIME</i></dt> 
<dd>delay in <i>DELAY_TIME</i> seconds before close (default 0)</dd> 
<dt><b>-p</b>=<i>PORT_NUM</i></dt> 
<dd>use <i>PORT_NUM</i> to established connections (default 45248)</dd> 
<dt><b>-c</b>=<i>CONN_NUM</i></dt> 
<dd>establish <i>CONN_NUM</i> connections (default 1000)</dd> 
<dt><b>-v</b>, verbose output (default off)</dt> 
 
<dt><b>-m</b>, multi listens. listen on burst size PSP (default off)</dt> 
 
<dt><b>-u</b>, run ud test (default no)</dt> 
 
<dt><b>-w</b>, wait for CR (default poll)</dt> 
 
<dt><b>-s</b>, run as server (default - run as server)</dt> 

</dl> <h2>EXAMPLES</h2>
<p>dtestcm -P ofa-v2-ib0 -v -s</p>

<pre>     Starts a server process with debug verbosity using provider ofa-v2-ib0.
</pre><p>dtestcm -P ofa-v2-ib0 -h server1-ib0</p>
<pre>     Starts a client process, using ofa-v2-ib0 provider to connect to hostname server1-ib0.
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dtest/">dtest</a>(1),</b> <b>dtestsrq(1),</b> <b>dtestx(1),</b> <b><a href="/docs/linux/man/1-dapltest/">dapltest</a>(1)</b></p>
 <h2>AUTHORS</h2>
<dl> 
<dt>Arlin Davis</dt> 
<dd>&lt;<i>arlin.r.davis@intel.com</i>&gt;</dd> 
<dt>Amir Hanania</dt> 
<dd>&lt;<i>amir.hanania@intel.com</i>&gt;</dd>
</dl>

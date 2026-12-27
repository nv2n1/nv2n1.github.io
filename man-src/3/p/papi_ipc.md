---
title: "papi_ipc(3)"
name: "papi_ipc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_ipc/"
description: "PAPI_ipc – Simplified call to get instructions per cycle, real and processor time."
---

<p>PAPI_ipc – Simplified call to get instructions per cycle, real and processor time.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface: </b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int PAPI_ipc( float *rtime, float *ptime, long long *ins, float *ipc );</p>
<p><b>Parameters</b></p>
<p><i>*rtime</i> realtime since the latest call
<br/>
<i>*ptime</i> process time since the latest call
<br/>
<i>*ins</i> instructions since the latest call
<br/>
<i>*ipc</i> incremental instructions per cycle since the latest call</p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i> The counters were already started by something other than PAPI_ipc().
<br/>
<i>PAPI_ENOEVNT</i> The events PAPI_TOT_INS and PAPI_TOT_CYC are not supported.
<br/>
<i>PAPI_ENOMEM</i> Insufficient memory to complete the operation.</p>
<p>The first call to PAPI_ipc() will initialize the PAPI interface, set up the counters to monitor PAPI_TOT_INS and PAPI_TOT_CYC events and start the counters.</p>
<p>Subsequent calls will read the counters and return real time, process time, instructions and the IPC rate since the latest call to PAPI_ipc().</p>
<p>PAPI_ipc() should return a ratio greater than 1.0, indicating instruction level parallelism within the chip. The larger this ratio the more effeciently the program is running. Note that PAPI_ipc() is thread-safe and can therefore be called by multiple threads.</p>
<p><b>See also</b></p>
<p>PAPI_flips_rate()</p><p>PAPI_flops_rate()</p>
<p>PAPI_epc()</p>
<p>PAPI_rate_stop()</p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>

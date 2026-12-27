---
title: "papi_epc(3)"
name: "papi_epc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_epc/"
description: "PAPI_epc – Simplified call to get arbitrary events per cycle, real and processor time."
---

<p>PAPI_epc – Simplified call to get arbitrary events per cycle, real and processor time.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface: </b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int PAPI_epc( int event, float *rtime, float *ptime, long long *ref, long long *core, long long *evt, float *epc );</p>
<p><b>Parameters</b></p>
<p><i>event</i> event code to be measured (0 defaults to PAPI_TOT_INS)
<br/>
<i>*rtime</i> realtime since the latest call
<br/>
<i>*ptime</i> process time since the latest call
<br/>
<i>*ref</i> incremental reference clock cycles since the latest call
<br/>
<i>*core</i> incremental core clock cycles since the latest call
<br/>
<i>*evt</i> events since the latest call
<br/>
<i>*epc</i> incremental events per cycle since the latest call</p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i> The counters were already started by something other than PAPI_epc().
<br/>
<i>PAPI_ENOEVNT</i> One of the requested events does not exist.
<br/>
<i>PAPI_ENOMEM</i> Insufficient memory to complete the operation.</p>
<p>The first call to PAPI_epc() will initialize the PAPI interface, set up the counters to monitor the user specified event, PAPI_TOT_CYC, and PAPI_REF_CYC (if it exists) and start the counters.</p>
<p>Subsequent calls will read the counters and return real time, process time, event counts, the core and reference cycle count and EPC rate since the latest call to PAPI_epc().</p>
<p>PAPI_epc() can provide a more detailed look at algorithm efficiency in light of clock variability in modern cpus. MFLOPS is no longer an adequate description of peak performance if clock rates can arbitrarily speed up or slow down. By allowing a user specified event and reporting reference cycles, core cycles and real time, <b>PAPI_epc</b> provides the information to compute an accurate effective clock rate, and an accurate measure of computational throughput. Note that PAPI_epc() is thread-safe and can therefore be called by multiple threads.</p>
<p><b>See also</b></p>
<p>PAPI_flips_rate()</p><p>PAPI_flops_rate()</p>
<p>PAPI_ipc()</p>
<p>PAPI_rate_stop()</p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>

---
title: "PAPI_flops_rate(3)"
name: "papi_flops_rate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_flops_rate/"
description: "PAPI_flops_rate – Simplified call to get Mflops/s (floating point operation rate), real and processor time."
---

<p>PAPI_flops_rate – Simplified call to get Mflops/s (floating point operation rate), real and processor time.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface: </b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int <b>PAPI_flops_rate</b> ( int event, float *rtime, float *ptime, long long *flpops, float *mflops );</p>
<p><b>Parameters</b></p>
<p><i>event</i> one of the three presets PAPI_FP_OPS, PAPI_SP_OPS or PAPI_DP_OPS
<br/>
<i>*rtime</i> realtime since the latest call
<br/>
<i>*ptime</i> process time since the latest call
<br/>
<i>*flpops</i> floating point operations since the latest call
<br/>
<i>*mflops</i> incremental (Mega) floating point operations per seconds since the latest call</p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i> The counters were already started by something other than PAPI_flops_rate().
<br/>
<i>PAPI_ENOEVNT</i> The floating point operations event does not exist.
<br/>
<i>PAPI_ENOMEM</i> Insufficient memory to complete the operation.</p>
<p>The first call to PAPI_flops_rate() will initialize the PAPI interface, set up the counters to monitor the floating point operations event and start the counters.</p>
<p>Subsequent calls will read the counters and return real time, process time, floating point operations and the Mflop/s rate since the latest call to PAPI_flops_rate().</p>
<p>PAPI_flops_rate() returns information related to theoretical floating point operations rather than simple instructions. It uses the floating point operations event which attempts to 'correctly' account for, e.g., FMA undercounts and FP Store overcounts. Note that PAPI_flops_rate() is thread-safe and can therefore be called by multiple threads.</p>
<p><b>See also</b></p>
<p>PAPI_flips_rate()</p><p>PAPI_ipc()</p>
<p>PAPI_epc()</p>
<p>PAPI_rate_stop()</p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>

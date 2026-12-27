---
title: "PAPI_flips_rate(3)"
name: "papi_flips_rate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_flips_rate/"
description: "PAPI_flips_rate – Simplified call to get Mflips/s (floating point instruction rate), real and processor time."
---

<p>PAPI_flips_rate – Simplified call to get Mflips/s (floating point instruction rate), real and processor time.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface: </b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int PAPI_flips_rate( int event, float *rtime, float *ptime, long long *flpins, float *mflips );</p>
<p><b>Parameters</b></p>
<p><i>event</i> one of the three presets PAPI_FP_INS, PAPI_VEC_SP or PAPI_VEC_DP
<br/>
<i>*rtime</i> realtime since the latest call
<br/>
<i>*ptime</i> process time since the latest call
<br/>
<i>*flpins</i> floating point instructions since the latest call
<br/>
<i>*mflips</i> incremental (Mega) floating point instructions per seconds since the latest call</p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i> The counters were already started by something other than PAPI_flips_rate().
<br/>
<i>PAPI_ENOEVNT</i> The floating point instructions event does not exist.
<br/>
<i>PAPI_ENOMEM</i> Insufficient memory to complete the operation.</p>
<p>The first call to PAPI_flips_rate() will initialize the PAPI interface, set up the counters to monitor the floating point instructions event and start the counters.</p>
<p>Subsequent calls will read the counters and return real time, process time, floating point instructions and the Mflip/s rate since the latest call to PAPI_flips_rate().</p>
<p>PAPI_flips_rate() returns information related to floating point instructions using the floating point instructions event. This is intended to measure instruction rate through the floating point pipe with no massaging. Note that PAPI_flips_rate() is thread-safe and can therefore be called by multiple threads.</p>
<p><b>See also</b></p>
<p>PAPI_flops_rate()</p><p>PAPI_ipc()</p>
<p>PAPI_epc()</p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>

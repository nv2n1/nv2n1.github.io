---
title: "papi_get_real_usec(3)"
name: "papi_get_real_usec"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_get_real_usec/"
description: "PAPI_get_real_usec – get real time counter value in microseconds"
---

<p>PAPI_get_real_usec – get real time counter value in microseconds</p>
  <h2>Detailed Description</h2>
<p>This function returns the total real time passed since some arbitrary starting point. The time is returned in microseconds. This call is equivalent to wall clock time.</p>
<p><b>Examples:</b></p> 

<pre>s = PAPI_get_real_cyc();
your_slow_code();
e = PAPI_get_real_cyc();
printf(&quot;Wallclock cycles: %lld\en&quot;,e-s);
</pre> <p><b>See also</b></p>
<p>PAPIF</p><p>PAPI</p>
<p><b>PAPI_get_virt_usec</b></p>
<p><b>PAPI_get_virt_cyc</b></p>
<p><b>PAPI_library_init</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>

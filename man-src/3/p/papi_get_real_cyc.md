---
title: "papi_get_real_cyc(3)"
name: "papi_get_real_cyc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_get_real_cyc/"
description: "PAPI_get_real_cyc – get real time counter value in clock cycles Returns the total real time passed since some arbitrary starting point. The time is returned in clock cycles. This call is equivalent to wall clock time."
---

<p>PAPI_get_real_cyc – get real time counter value in clock cycles Returns the total real time passed since some arbitrary starting point. The time is returned in clock cycles. This call is equivalent to wall clock time.</p>
  <h2>Detailed Description</h2>
<p><b>Examples:</b></p> 

<pre>s = PAPI_get_real_cyc();
your_slow_code();
e = PAPI_get_real_cyc();
printf(&quot;Wallclock cycles: %lld\en&quot;,e-s);
</pre> <p><b>See also</b></p>
<p>PAPIF PAPI <b>PAPI_get_virt_usec</b> <b>PAPI_get_virt_cyc</b> <b>PAPI_library_init</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>

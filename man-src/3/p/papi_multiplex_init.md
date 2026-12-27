---
title: "papi_multiplex_init(3)"
name: "papi_multiplex_init"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_multiplex_init/"
description: "PAPI_multiplex_init – Initialize multiplex support in the PAPI library."
---

<p>PAPI_multiplex_init – Initialize multiplex support in the PAPI library.</p>
  <h2>Detailed Description</h2>
<p>PAPI_multiplex_init() enables and initializes multiplex support in the PAPI library. Multiplexing allows a user to count more events than total physical counters by time sharing the existing counters at some loss in precision. Applications that make no use of multiplexing do not need to call this routine.</p>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int <b>PAPI_multiplex_init</b> (void);</p>
<p><b>Examples</b></p> 

<pre>retval = PAPI_multiplex_init();
</pre> <p><b>Return values</b></p>
<p><i>PAPI_OK</i> This call always returns PAPI_OK</p>
<p><b>See also</b></p>
<p><b>PAPI_set_multiplex</b></p><p><b>PAPI_get_multiplex</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>

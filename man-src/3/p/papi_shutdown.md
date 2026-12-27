---
title: "papi_shutdown(3)"
name: "papi_shutdown"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_shutdown/"
description: "PAPI_shutdown – Finish using PAPI and free all related resources."
---

<p>PAPI_shutdown – Finish using PAPI and free all related resources.</p>
  <h2>Detailed Description</h2>
<p><b>C Prototype:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> void PAPI_shutdown( void );</p>
<p>PAPI_shutdown() is an exit function used by the PAPI Library to free resources and shut down when certain error conditions arise. It is not necessary for the user to call this function, but doing so allows the user to have the capability to free memory and resources used by the PAPI Library.</p>
<p><b>See also</b></p>
<p>PAPI_init_library</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>

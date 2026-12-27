---
title: "papi_library_init(3)"
name: "papi_library_init"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_library_init/"
description: "PAPI_library_init – initialize the PAPI library."
---

<p>PAPI_library_init – initialize the PAPI library.</p>
  <h2>Detailed Description</h2>
<p><b>Parameters</b></p>
<p><i>version</i> upon initialization, PAPI checks the argument against the internal value of PAPI_VER_CURRENT when the library was compiled. This guards against portability problems when updating the PAPI shared libraries on your system.</p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i> <b>papi.h</b> is different from the version used to compile the PAPI library.
<br/>
<i>PAPI_ENOMEM</i> Insufficient memory to complete the operation.
<br/>
<i>PAPI_ECMP</i> This component does not support the underlying hardware.
<br/>
<i>PAPI_ESYS</i> A system or C library call failed inside PAPI, see the errno variable.</p>
<p>PAPI_library_init() initializes the PAPI library. PAPI_is_initialized() check for initialization. It must be called before any low level PAPI functions can be used. If your application is making use of threads <b>PAPI_thread_init</b> must also be called prior to making any calls to the library other than PAPI_library_init() .</p>
<p><b>Examples:</b></p> 

<pre>int retval;
retval = PAPI_library_init(PAPI_VER_CURRENT);
if (retval != PAPI_VER_CURRENT &amp;&amp; retval &gt; 0) {
    fprintf(stderr,&quot;PAPI library version mismatch!\en&quot;);
    exit(1); }
if (retval &lt; 0)
    handle_error(retval);
retval = PAPI_is_initialized();
if (retval != PAPI_LOW_LEVEL_INITED)
    handle_error(retval)    
</pre> <p><b>See also</b></p>
<p><b>PAPI_thread_init</b> PAPI</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>

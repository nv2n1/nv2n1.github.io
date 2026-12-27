---
title: "papi_strerror(3)"
name: "papi_strerror"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_strerror/"
description: "PAPI_strerror – Returns a string describing the PAPI error code."
---

<p>PAPI_strerror – Returns a string describing the PAPI error code.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> char * PAPI_strerror( int errorCode );</p>
<p><b>Parameters</b></p>
<p><i>code</i>
<br/> -- the error code to interpret</p>
<p><b>Return values</b></p>
<p><i>*error</i> -- a pointer to the error string.
<br/>
<i>NULL</i> -- the input error code to PAPI_strerror() is invalid.</p>
<p>PAPI_strerror() returns a pointer to the error message corresponding to the error code code. If the call fails the function returns the NULL pointer. This function is not implemented in Fortran.</p>
<p><b>Example:</b></p> 

<pre>int ret;
int EventSet = PAPI_NULL;
int native = 0x0;
char error_str[PAPI_MAX_STR_LEN];
ret = PAPI_create_eventset(&amp;EventSet);
if (ret != PAPI_OK)
{
   fprintf(stderr, &quot;PAPI error %d: %s\n&quot;, ret, PAPI_strerror(retval));
   exit(1);
}
// Add Total Instructions Executed to our EventSet
ret = PAPI_add_event(EventSet, PAPI_TOT_INS);
if (ret != PAPI_OK)
{
   PAPI_perror( &quot;PAPI_add_event&quot;);
   fprintf(stderr,&quot;PAPI_error %d: %s\n&quot;, ret, error_str);
   exit(1);
}
// Start counting
ret = PAPI_start(EventSet);
if (ret != PAPI_OK) handle_error(ret);
</pre> <p><b>See also</b></p>
<p><b>PAPI_perror</b> <b>PAPI_set_opt</b> <b>PAPI_get_opt</b> <b>PAPI_shutdown</b> <b>PAPI_set_debug</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>

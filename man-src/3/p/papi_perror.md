---
title: "papi_perror(3)"
name: "papi_perror"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_perror/"
description: "PAPI_perror – Produces a string on standard error, describing the last library error."
---

<p>PAPI_perror – Produces a string on standard error, describing the last library error.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> void PAPI_perror( const char *s );</p>
<p><b>Parameters</b></p>
<p><i>s</i> -- Optional message to print before the string describing the last error message.</p>
<p>The routine PAPI_perror() produces a message on the standard error output, describing the last error encountered during a call to PAPI. If s is not NULL, s is printed, followed by a colon and a space. Then the error message and a new-line are printed.</p>
<p><b>Example:</b></p> 

<pre>int ret;
int EventSet = PAPI_NULL;
int native = 0x0;
ret = PAPI_create_eventset(&amp;EventSet);
if (ret != PAPI_OK)
{
   fprintf(stderr, \&quot;PAPI error %d: %s\\n\&quot;, ret, PAPI_strerror(retval));
   exit(1);
}
// Add Total Instructions Executed to our EventSet
ret = PAPI_add_event(EventSet, PAPI_TOT_INS);
if (ret != PAPI_OK)
{
   PAPI_perror( &quot;PAPI_add_event&quot; );
   exit(1);
}
// Start counting
ret = PAPI_start(EventSet);
if (ret != PAPI_OK) handle_error(ret);
</pre> <p><b>See also</b></p>
<p><b>PAPI_strerror</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>

---
title: "papi_thread_id(3)"
name: "papi_thread_id"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_thread_id/"
description: "PAPI_thread_id – Get the thread identifier of the current thread."
---

<p>PAPI_thread_id – Get the thread identifier of the current thread.</p>
  <h2>Detailed Description</h2>
<p><b>Return values</b></p>
<p><i>PAPI_EMISC</i> is returned if there are no threads registered.
<br/>
<i>-1</i> is returned if the thread id function returns an error.</p>
<p>This function returns a valid thread identifier. It calls the function registered with PAPI through a call to PAPI_thread_init().</p>

<pre>unsigned long tid;
if ((tid = PAPI_thread_id()) == (unsigned long int)-1 )
    exit(1);
printf(&quot;Initial thread id is: %lu\n&quot;, tid );</pre>
<p><b>See also</b></p>
<p><b>PAPI_thread_init</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>

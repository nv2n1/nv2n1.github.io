---
title: "zmq_strerror(3)"
name: "zmq_strerror"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_strerror/"
description: "zmq_strerror – get 0MQ error message string"
---

<p>zmq_strerror – get 0MQ error message string</p> <h2>SYNOPSIS</h2>
<pre><code>const char *zmq_strerror (int
  errnum);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_strerror()</i> function shall return a pointer to an error message string corresponding to the error number specified by the <i>errnum</i> argument. As 0MQ defines additional error numbers over and above those defined by the operating system, applications should use <i>zmq_strerror()</i> in preference to the standard <i>strerror()</i> function.</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_strerror()</i> function shall return a pointer to an error message string.</p> <h2>ERRORS</h2>
<p>No errors are defined.</p> <h2>EXAMPLE</h2>
<p><b>Displaying an error message when a 0MQ context cannot be initialised</b>.</p>
 <pre>void *ctx = zmq_init (1, 1, 0);
if (!ctx) {
    printf (&quot;Error occurred during zmq_init(): %s\n&quot;, zmq_strerror (errno));
    abort ();
}</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>

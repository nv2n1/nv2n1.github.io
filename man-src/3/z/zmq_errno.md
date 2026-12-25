---
title: "zmq_errno(3)"
name: "zmq_errno"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_errno/"
description: "zmq_errno – retrieve value of errno for the calling thread"
---

<p>zmq_errno – retrieve value of errno for the calling thread</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_errno (void);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_errno()</i> function shall retrieve the value of the <i>errno</i> variable for the calling thread.</p>
<p>The <i>zmq_errno()</i> function is provided to assist users on non-POSIX systems who are experiencing issues with retrieving the correct value of <i>errno</i> directly. Specifically, users on Win32 systems whose application is using a different C run-time library from the C run-time library in use by 0MQ will need to use <i>zmq_errno()</i> for correct operation.</p>

<p><br/>
<b>Important</b></p><p>Users not experiencing issues with retrieving the correct value of <i>errno</i> should not use this function and should instead access the <i>errno</i> variable directly.</p>
 <h2>RETURN VALUE</h2>
<p>The <i>zmq_errno()</i> function shall return the value of the <i>errno</i> variable for the calling thread.</p> <h2>ERRORS</h2>
<p>No errors are defined.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>

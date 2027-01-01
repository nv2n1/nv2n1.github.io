---
title: "sg_set_error_with_errno_code(3)"
name: "sg_set_error_with_errno_code"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sg_set_error_with_errno_code/"
description: "sg_set_error, sg_set_error_with_errno, sg_set_error_with_errno_code, sg_clear_error – sets the error condition"
---

<p>sg_set_error, sg_set_error_with_errno, sg_set_error_with_errno_code, sg_clear_error – sets the error condition</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;statgrab.h&gt;
sg_error sg_set_error
(sg_error code, const char *arg);
sg_error sg_set_error_with_errno
(sg_error code, const char *arg);
sg_error sg_set_error_with_errno_code
(sg_error code, const char *arg, int errno_value);
void sg_clear_error
(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>sg_set_error</b>() sets the occurred error condition together with an argument. The argument is usually descriptive, eg. the file name which failed to open.</p>
<p><b>sg_set_error_with_errno</b>() sets the occurred error condition together with an argument and the value of the system libraries errno value. The argument is usually descriptive, eg. the name of the failed <b>sysctl</b>() call.</p>
<p><b>sg_set_error_with_errno_code</b>() sets the occurred error condition together with an argument and an error value of a system library call which doesn't set the errno value (eg. the pthread_* calls). The argument is usually descriptive, eg. the name of the mutex failed to get locked.</p>
<p><b>sg_clear_error</b>() clears the current error condition.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-statgrab/">statgrab</a></b>(3)</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>

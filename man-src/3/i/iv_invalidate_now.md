---

title: "iv_invalidate_now(3)"
name: "iv_invalidate_now"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iv_invalidate_now/"
description: "iv_now, iv_validate_now, iv_invalidate_now – ivykis time handling"
---

<p>iv_now, iv_validate_now, iv_invalidate_now – ivykis time handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iv.h&gt;
extern struct timespec iv_now;
void iv_validate_now(void);
void iv_invalidate_now(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>iv_now</b> is a global variable that represents a monotonic timer.</p>
<p>The contents of <b>iv_now</b> might be stale. Calling the function <b>iv_validate_now</b> ensures that the current contents of <b>iv_now</b> are up-to-date.</p>
<p>The function <b>iv_invalidate_now</b> is called to invalidate the currently cached time. This function should be called after any operation that takes a significant amount of wall clock time.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3), <b><a href="/docs/linux/man/3-iv_examples/">iv_examples</a></b>(3)</p>

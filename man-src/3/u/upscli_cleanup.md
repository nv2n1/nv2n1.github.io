---
title: "upscli_cleanup(3)"
name: "upscli_cleanup"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_cleanup/"
description: "upscli_cleanup – Clean-up upsclient module after usage."
---

<p>upscli_cleanup – Clean-up upsclient module after usage.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        int upscli_cleanup(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_cleanup()</b> function flushes SSL caches and frees memory used internally in upsclient module.</p> <h2>RETURN VALUE</h2>
<p>The <b>upscli_cleanup()</b> function returns <i>1</i> on success, or <i>-1</i> if an error occurs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-upscli_init/">upscli_init</a></b>(3), <b><a href="/docs/linux/man/3-upscli_strerror/">upscli_strerror</a></b>(3), <b><a href="/docs/linux/man/3-upscli_upserror/">upscli_upserror</a></b>(3)</p>

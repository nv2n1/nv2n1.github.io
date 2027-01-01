---
title: "sg_unlock_mutex(3)"
name: "sg_unlock_mutex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sg_unlock_mutex/"
description: "sg_lock_mutex, sg_unlock_mutex – guard not MT-safe system API"
---

<p>sg_lock_mutex, sg_unlock_mutex – guard not MT-safe system API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;statgrab.h&gt;
sg_error sg_lock_mutex
(char const *mutex_name);
sg_error sg_unlock_mutex
(char const *mutex_name);</code></pre> <h2>RETURN VALUES</h2>
<p>Both functions return a statgrab error code.</p>
<p><b>error code</b>: SG_ERROR_NONE <br/> <b>description</b>: No error</p>
<p><b>error code</b>: SG_ERROR_INVALID_ARGUMENT <br/> <b>description</b>: Unknown name for mutex</p>
<p><b>error code</b>: SG_ERROR_MUTEX_LOCK <br/> <b>description</b>: thread library error, error code is set with the delivered value</p>
<p><b>error code</b>: SG_ERROR_MUTEX_UNLOCK <br/> <b>description</b>: thread library error, error code is set with the delivered value</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-statgrab/">statgrab</a></b>(3)</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>

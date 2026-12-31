---
title: "fdestroy(3)"
name: "fdestroy"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fdestroy/"
description: "fDestroy – destroy a lock."
---

<p>fDestroy – destroy a lock.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/ulocks.h&gt;
void fDestroy(int lock);</code></pre><h2>ARGUMENTS</h2>
<p>lock - Lock to destroy.</p>
 <h2>DESCRIPTION</h2>
<p>Destroys the lock &lt;lock&gt; that was created by fCreate() or fFind().</p>
<p>MT-Level: Safe for unique &lt;lock&gt;.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mcreate/">mCreate</a></b>(3), <b><a href="/docs/linux/man/3-fcreate/">fCreate</a></b>(3), <b><a href="/docs/linux/man/3-munlock/">mUnlock</a></b>(3), <b><a href="/docs/linux/man/3-funlock/">fUnlock</a></b>(3), <b><a href="/docs/linux/man/3-cbroadcast/">cBroadcast</a></b>(3), <b><a href="/docs/linux/man/3-csignal/">cSignal</a></b>(3), <b><a href="/docs/linux/man/3-ffind/">fFind</a></b>(3), <b><a href="/docs/linux/man/3-cdestroy/">cDestroy</a></b>(3), <b><a href="/docs/linux/man/3-ccreate/">cCreate</a></b>(3), <b><a href="/docs/linux/man/3-mdestroy/">mDestroy</a></b>(3), <b><a href="/docs/linux/man/3-cwait/">cWait</a></b>(3), <b><a href="/docs/linux/man/3-flock/">fLock</a></b>(3), <b><a href="/docs/linux/man/3-fdestroy/">fDestroy</a></b>(3), <b>mLock</b></p>

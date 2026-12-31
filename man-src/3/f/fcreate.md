---
title: "fcreate(3)"
name: "fcreate"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcreate/"
description: "fCreate – create a file lock."
---

<p>fCreate – create a file lock.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/ulocks.h&gt;
NEOERR *fCreate(int *plock, const char *file);</code></pre><h2>ARGUMENTS</h2>
<p>plock - place for lock. <br/> file - path of file to use as lock.</p>
 <h2>DESCRIPTION</h2>
<p>Creates a file lock on named file &lt;file&gt;. The lock is returned in &lt;plock&gt;.</p>
<p>MT-Level: Safe.</p>
 <h2>RETURN VALUE</h2>
<p>plock - set to lock identifier.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mcreate/">mCreate</a></b>(3), <b><a href="/docs/linux/man/3-fcreate/">fCreate</a></b>(3), <b><a href="/docs/linux/man/3-munlock/">mUnlock</a></b>(3), <b><a href="/docs/linux/man/3-funlock/">fUnlock</a></b>(3), <b><a href="/docs/linux/man/3-cbroadcast/">cBroadcast</a></b>(3), <b><a href="/docs/linux/man/3-csignal/">cSignal</a></b>(3), <b><a href="/docs/linux/man/3-ffind/">fFind</a></b>(3), <b><a href="/docs/linux/man/3-cdestroy/">cDestroy</a></b>(3), <b><a href="/docs/linux/man/3-ccreate/">cCreate</a></b>(3), <b><a href="/docs/linux/man/3-mdestroy/">mDestroy</a></b>(3), <b><a href="/docs/linux/man/3-cwait/">cWait</a></b>(3), <b><a href="/docs/linux/man/3-flock/">fLock</a></b>(3), <b><a href="/docs/linux/man/3-fdestroy/">fDestroy</a></b>(3), <b>mLock</b></p>

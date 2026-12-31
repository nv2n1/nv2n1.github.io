---
title: "ffind(3)"
name: "ffind"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffind/"
description: "fFind – find a file lock."
---

<p>fFind – find a file lock.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/ulocks.h&gt;
NEOERR *fFind(int *plock, const char *file);</code></pre><h2>ARGUMENTS</h2>
<p>plock - place for lock. <br/> file - path of file to use as lock.</p>
 <h2>DESCRIPTION</h2>
<p>Find a file identified by the path &lt;file&gt;, and returns a lock identifier for it in &lt;plock&gt;. If the file doesn't exist, returns true.</p>
<p>MT-Level: Safe.</p>
 <h2>RETURN VALUE</h2>
<p>plock - set to lock identifier.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mcreate/">mCreate</a></b>(3), <b><a href="/docs/linux/man/3-fcreate/">fCreate</a></b>(3), <b><a href="/docs/linux/man/3-munlock/">mUnlock</a></b>(3), <b><a href="/docs/linux/man/3-funlock/">fUnlock</a></b>(3), <b><a href="/docs/linux/man/3-cbroadcast/">cBroadcast</a></b>(3), <b><a href="/docs/linux/man/3-csignal/">cSignal</a></b>(3), <b><a href="/docs/linux/man/3-ffind/">fFind</a></b>(3), <b><a href="/docs/linux/man/3-cdestroy/">cDestroy</a></b>(3), <b><a href="/docs/linux/man/3-ccreate/">cCreate</a></b>(3), <b><a href="/docs/linux/man/3-mdestroy/">mDestroy</a></b>(3), <b><a href="/docs/linux/man/3-cwait/">cWait</a></b>(3), <b><a href="/docs/linux/man/3-flock/">fLock</a></b>(3), <b><a href="/docs/linux/man/3-fdestroy/">fDestroy</a></b>(3), <b>mLock</b></p>

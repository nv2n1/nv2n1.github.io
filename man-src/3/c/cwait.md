---
title: "cwait(3)"
name: "cwait"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cwait/"
description: "cWait – wait a condition variable signal."
---

<p>cWait – wait a condition variable signal.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/ulocks.h&gt;
NEOERR *cWait(pthread_cond_t *cond, pthread_mutex_t *mutex);</code></pre><h2>ARGUMENTS</h2>
<p>cond - condition variable to wait on. <br/> mutex - locked mutex to protect &lt;cond&gt;.</p>
 <h2>DESCRIPTION</h2>
<p>Waits for a signal on condition variable &lt;cond&gt;. The mutex &lt;mutex&gt; must be locked by the thread.</p>
<p>MT-Level: Safe.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mcreate/">mCreate</a></b>(3), <b><a href="/docs/linux/man/3-fcreate/">fCreate</a></b>(3), <b><a href="/docs/linux/man/3-munlock/">mUnlock</a></b>(3), <b><a href="/docs/linux/man/3-funlock/">fUnlock</a></b>(3), <b><a href="/docs/linux/man/3-cbroadcast/">cBroadcast</a></b>(3), <b><a href="/docs/linux/man/3-csignal/">cSignal</a></b>(3), <b><a href="/docs/linux/man/3-ffind/">fFind</a></b>(3), <b><a href="/docs/linux/man/3-cdestroy/">cDestroy</a></b>(3), <b><a href="/docs/linux/man/3-ccreate/">cCreate</a></b>(3), <b><a href="/docs/linux/man/3-mdestroy/">mDestroy</a></b>(3), <b><a href="/docs/linux/man/3-cwait/">cWait</a></b>(3), <b><a href="/docs/linux/man/3-flock/">fLock</a></b>(3), <b><a href="/docs/linux/man/3-fdestroy/">fDestroy</a></b>(3), <b>mLock</b></p>

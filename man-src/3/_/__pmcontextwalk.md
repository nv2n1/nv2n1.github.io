---
title: "__pmContextWalk(3)"
name: "__pmcontextwalk"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmcontextwalk/"
description: "__pmContextWalk – traversal of all PMAPI contexts"
---

<p><b>__pmContextWalk</b> - traversal of all PMAPI contexts</p> <h2>C SYNOPSIS</h2>
<p><b>#include &quot;pmapi.h&quot;</b> <br/> #include &quot;libpcp.h&quot;</p>
<p>void (*__pmContextWalkCallback)(void *<i>handle</i>, __pmContext *<i>ctxp</i>); <br/> int __pmContextWalk(void *<i>handle</i>, __pmContextWalkCallback <i>callback</i>,</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p><b>__pmContextWalk</b> provides a thread-safe and lock-safe way of processing each active PMAPI context in turn.</p>
<p>For each valid PMAPI context, <i>callback</i> is called with <i>handle</i> passed in from the <b>__pmContextWalk</b> caller and <i>ctxp</i> pointing to a context for which the <i>c_lock</i> lock has been acquired. The <i>handle</i> argument is a pointer to an arbitrary object that may be shared between the <b>__pmContextWalk</b> caller and the <i>callback</i> routine, but is not otherwise accessed by <b>__pmContextWalk</b>, so could be <b>NULL</b>.</p>
<p>The per-context <i>c_lock</i> is released by <b>__pmContextWalk</b> after <i>callback</i> is called and should not be unlocked by <i>callback</i>.</p>
<p>For the duration of the call to <b>__pmContextWalk</b> all context initiation (via <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3), <b>pmDupContext (3)</b> or <b><a href="/docs/linux/man/3-pmreconnectcontext/">pmReconnectContext</a></b>(3)) and teardown (via <b><a href="/docs/linux/man/3-pmdestroycontext/">pmDestroyContext</a></b>(3)) is blocked.</p> <h2>RETURN VALUES</h2>
<p><b>__pmContextWalk</b> returns the number of contexts processed and hence the number of times <i>callback</i> was called, else a negative value suitable for reporting with <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmdestroycontext/">pmDestroyContext</a></b>(3), <b><a href="/docs/linux/man/3-pmdupcontext/">pmDupContext</a></b>(3), <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3) and <b><a href="/docs/linux/man/3-pmreconnectcontext/">pmReconnectContext</a></b>(3).</p>

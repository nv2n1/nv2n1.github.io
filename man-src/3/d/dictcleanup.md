---
title: "dictcleanup(3)"
name: "dictcleanup"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dictcleanup/"
description: "dictCleanup – cleanup dictionary"
---

<p>dictCleanup – cleanup dictionary</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/dict.h&gt;
void dictCleanup(dictCtx dict, dictCleanupFunc cleanup, void *rock);</code></pre><h2>ARGUMENTS</h2>
<p>dict - dictionary to cleanup <br/> cleanup - cleanup callback <br/> rock - to pass to &lt;cleanup&gt;</p>
 <h2>DESCRIPTION</h2>
<p>Calls &lt;cleanup&gt; for every item in &lt;dict&gt;. If &lt;cleanup&gt; returns true, then item is removed from &lt;dict&gt;.</p>
<p>MT-Level: Safe if &lt;dict&gt; thread-safe.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dictdestroy/">dictDestroy</a></b>(3), <b><a href="/docs/linux/man/3-dictcleanup/">dictCleanup</a></b>(3), <b><a href="/docs/linux/man/3-dictreleaselock/">dictReleaseLock</a></b>(3), <b><a href="/docs/linux/man/3-dictremove/">dictRemove</a></b>(3), <b><a href="/docs/linux/man/3-dictnext/">dictNext</a></b>(3), <b><a href="/docs/linux/man/3-dictcreate/">dictCreate</a></b>(3), <b><a href="/docs/linux/man/3-dictsetvalue/">dictSetValue</a></b>(3), <b><a href="/docs/linux/man/3-dictmodifyvalue/">dictModifyValue</a></b>(3), <b>dictSearch</b></p>

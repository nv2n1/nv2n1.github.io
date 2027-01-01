---
title: "localsearch-index(1)"
name: "localsearch-index"
section: "1"
letter: "l"
url: "/docs/linux/man/1-localsearch-index/"
description: "localsearch-index – List and change indexed folders"
---

<p>localsearch-index – List and change indexed folders</p> <h2>SYNOPSIS</h2>
<pre><code>localsearch index
localsearch index --add [--recursive] &lt;dir&gt; [[dir] ...]
localsearch index --remove &lt;path&gt; [[dir] ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command causes the LocalSearch indexer to process the given directories. These changes are persistent across future restarts.</p>
<p>If invoked without arguments, the currently indexed locations will be listed.</p> <h2>SEE ALSO</h2>
<p><b>localsearch-3</b>(1).</p>

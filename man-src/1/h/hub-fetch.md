---
title: "hub-fetch(1)"
name: "hub-fetch"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-fetch/"
description: "hub-fetch – Add missing remotes prior to performing git fetch."
---

<p>hub-fetch – Add missing remotes prior to performing git fetch.</p> <h2>SYNOPSIS</h2>
<pre><code>hub fetch USER[,USER2...]</code></pre><h2>EXAMPLES</h2> <pre>$ hub fetch --multiple jingweno mislav
&gt; git remote add jingweno git://github.com/jingweno/REPO.git
&gt; git remote add mislav git://github.com/mislav/REPO.git
&gt; git fetch jingweno
&gt; git fetch mislav</pre> <h2>SEE ALSO</h2>
<p>hub-remote(1), <a href="/docs/linux/man/1-hub/">hub</a>(1), <a href="/docs/linux/man/1-git-fetch/">git-fetch</a>(1)</p>

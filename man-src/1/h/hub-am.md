---
title: "hub-am(1)"
name: "hub-am"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-am/"
description: "hub-am – Replicate commits from a GitHub pull request locally."
---

<p>hub-am – Replicate commits from a GitHub pull request locally.</p> <h2>SYNOPSIS</h2>
<pre><code>hub am [-3] GITHUB-URL</code></pre><h2>OPTIONS</h2>
<p>-3</p>
<p>(Recommended) See <a href="/docs/linux/man/1-git-am/">git-am</a>(1).</p>
<p><i>GITHUB-URL</i></p>
<p>A URL to a pull request or commit on GitHub.</p> <h2>EXAMPLES</h2> <pre>$ hub am -3 https://github.com/jingweno/gh/pull/55
&gt; curl https://github.com/jingweno/gh/pull/55.patch -o /tmp/55.patch
&gt; git am -3 /tmp/55.patch</pre> <h2>SEE ALSO</h2>
<p>hub-apply(1), hub-cherry-pick(1), <a href="/docs/linux/man/1-hub/">hub</a>(1), <a href="/docs/linux/man/1-git-am/">git-am</a>(1)</p>

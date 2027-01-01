---
title: "hub-checkout(1)"
name: "hub-checkout"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-checkout/"
description: "hub-checkout – Check out the head of a pull request as a local branch."
---

<p>hub-checkout – Check out the head of a pull request as a local branch.</p> <h2>SYNOPSIS</h2>
<pre><code>hub checkout PULLREQ-URL [BRANCH]</code></pre><h2>EXAMPLES</h2> <pre>$ hub checkout https://github.com/jingweno/gh/pull/73
&gt; git fetch origin pull/73/head:jingweno-feature
&gt; git checkout jingweno-feature</pre> <h2>SEE ALSO</h2>
<p>hub-merge(1), hub-am(1), <a href="/docs/linux/man/1-hub/">hub</a>(1), <a href="/docs/linux/man/1-git-checkout/">git-checkout</a>(1)</p>

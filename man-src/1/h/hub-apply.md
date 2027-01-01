---
title: "hub-apply(1)"
name: "hub-apply"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-apply/"
description: "hub-apply – Download a patch from GitHub and apply it locally."
---

<p>hub-apply – Download a patch from GitHub and apply it locally.</p> <h2>SYNOPSIS</h2>
<pre><code>hub apply GITHUB-URL</code></pre><h2>OPTIONS</h2>
<p><i>GITHUB-URL</i></p>
<p>A URL to a pull request or commit on GitHub.</p> <h2>EXAMPLES</h2> <pre>$ hub apply https://github.com/jingweno/gh/pull/55
&gt; curl https://github.com/jingweno/gh/pull/55.patch -o /tmp/55.patch
&gt; git apply /tmp/55.patch</pre> <h2>SEE ALSO</h2>
<p>hub-am(1), <a href="/docs/linux/man/1-hub/">hub</a>(1), <a href="/docs/linux/man/1-git-apply/">git-apply</a>(1)</p>

---
title: "lesstty(1)"
name: "lesstty"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lesstty/"
description: "lesstty – execute a program redirecting its output to a color-capable pager"
---

<p>lesstty – execute a program redirecting its output to a color-capable pager</p> <h2>SYNOPSIS</h2>
<pre><code>lesstty command [ args... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lesstty</b> runs a program that ordinarily behaves differently when its output is redirected, and sends it output to <b>less -R</b> for viewing.</p>
<p>This is merely a shorthand for <i>pipetty command | less -R</i> that passes errors from <i>command</i>.</p> <h2>SEE ALSO</h2>
<p><b>pipetty</b>(1), <b><a href="/docs/linux/man/1-less/">less</a></b>(1).</p>

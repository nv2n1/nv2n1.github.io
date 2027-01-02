---
title: "pipetty(1)"
name: "pipetty"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pipetty/"
description: "pipetty – a tool to pipe from a pseudoterminal"
---

<p>pipetty – a tool to pipe from a pseudoterminal</p> <h2>SYNOPSIS</h2>
<pre><code>pipetty command [ args... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>pipetty</b> lets you make a program unaware that its output is being redirected. This is usually useful for tools that detect whether they're run from a terminal and modify their output, typically colorizing it only when run interactively.</p>
<p>Usually, disabling colors when redirected is a good thing as most tools can't cope with ANSI codes. Use <b>pipetty</b> when you do want colors, like when you're going to feed that output to <b>ansi2html</b> or <b>less -R</b>.</p> <h2>CAVEATS</h2>
<p>Certain programs, such as <b>bash</b>, don't quite like their stdin to be on a different terminal than stdout.</p> <h2>SEE ALSO</h2>
<p><b>ansi2html</b>(1), <b>ansi2txt</b>(1), <b><a href="/docs/linux/man/1-less/">less</a></b>(1).</p>

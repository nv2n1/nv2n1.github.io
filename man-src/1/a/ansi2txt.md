---
title: "ansi2txt(1)"
name: "ansi2txt"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ansi2txt/"
description: "ansi2txt – ansi to plain text converter"
---

<p>ansi2txt – ansi to plain text converter</p> <h2>SYNOPSIS</h2>
<pre><code>ansi2txt &lt; log &gt; outfile</code></pre><h2>DESCRIPTION</h2>
<p><b>ansi2txt</b> can be used to convert text containing ANSI color codes (such as MUD logs, text processed by syntax highlighters, colorgcc, colordiff, ccze, loco, etc) into plain ASCII text. It works as a filter, reading from stdin, removing all ANSI codes and sending the output to stdout.</p> <h2>CAVEATS</h2>
<p>All ANSI codes are simply ignored, including all cursor positioning ones. Sometimes this is what you want, sometimes it isn't.</p> <h2>SEE ALSO</h2>
<p><b>ansi2html</b>(1), <b>ttyrec2ansi</b>(1), <b>pipetty</b>(1).</p>

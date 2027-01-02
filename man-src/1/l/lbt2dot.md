---
title: "lbt2dot(1)"
name: "lbt2dot"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lbt2dot/"
description: "lbt – LTL to Büchi Translator"
---

<p>lbt – LTL to Büchi Translator</p> <h2>SYNOPSIS</h2>
<pre><code>lbt &lt; formula.txt &gt; automaton.txt
lbt2dot &lt; automaton.txt &gt; automaton.dot</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>lbt</b> and <b>lbt2dot</b> commands. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page. Instead, it has documentation in HTML format; see below.</p>
<p><b>lbt</b> is a filter that translates a linear temporal logic (LTL) formula to a corresponding generalized Büchi automaton. The translation is based on the algorithm by Gerth, Peled and Vardi presented at PSTV'95, <i>Simple on-the-fly automatic verification of linear temporal logic</i>. Hardly any optimizations are implemented, and the generated automaton is often bigger than necessary. But on the other hand, it should always be correct. <br/> The filter <b>lbt2dot</b> can be used to translate Büchi automata from the <b>lbt</b> output format to GraphViz format for visualization.</p> <h2>EXAMPLE</h2>
<p><b>echo</b> G p0 | <b>lbt</b> | <b>lbt2dot</b> | <b>dotty</b> -</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dotty/">dotty</a></b>(1).</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/doc/lbt/html/index.html</i></dt> 
<dd>The real documentation for LBT.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Marko Mäkelä &lt;msmakela@tcs.hut.fi&gt;, for the Debian GNU/Linux system (but may be used by others). The <b>lbt</b> program was written by <b>Mauno Rönkkö</b> and <b>Heikki Tauriainen,</b> and it was optimized by <b>Marko Mäkelä,</b> who also wrote the <b>lbt2dot</b> filter. Please see the copyright file in <i>/usr/share/doc/lbt</i> for details.</p>

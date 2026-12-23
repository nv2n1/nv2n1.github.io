---
title: "ctags-universal-lang-systemtap(7)"
name: "ctags-universal-lang-systemtap"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-lang-systemtap/"
description: "ctags-lang-systemtap – Random notes about tagging SystemTap source code with Universal Ctags"
---

<p>ctags-lang-systemtap - Random notes about tagging SystemTap source code with Universal Ctags</p> <h2>SYNOPSIS</h2>
<pre><code>ctags ... --languages=+SystemTap ...
ctags ... --language-force=SystemTap ...
ctags ... --map-SystemTap=+.stp ...</code></pre><h2>DESCRIPTION</h2>
<p>This man page gathers random notes about tagging SystemTap scripts.</p> <h3>Guests</h3>
<p>The SystemTap parser runs CPreProcessor as a guest parser on the areas surrounded by <i>%{</i> and <i>%}</i>.</p>
<p>&quot;input.stp&quot;</p> 
<pre>%{
#define X 1
%}
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE -o - --sort=no --extras=+{guest} input.stp&quot;</p> 
<pre>X       input.stp       /^#define X /;&quot; d       file:
</pre>
<h2>VERSIONS</h2> <h3>Change since &quot;0.0&quot;</h3> <dl> 
<dt>•</dt> 
<dd>New role <b>attached</b> for <b>probe</b> kind</dd>
</dl><h2>SEE ALSO</h2>
<p>ctags(1), SystemTap Language Reference &lt;https://sourceware.org/systemtap/langref&gt; (&lt;https://sourceware.org/systemtap/langref/&gt;)</p>

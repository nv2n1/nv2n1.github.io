---
title: "rbasm(1)"
name: "rbasm"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rbasm/"
description: "rbasm – local assemble fragments around restriction sites"
---

<p>rbasm – local assemble fragments around restriction sites</p> <h2>SYNOPSIS</h2>
<pre><code>ef [options]</code></pre><h2>DESCRIPTION</h2>
<p>Local assemble fragments around restriction sites</p>
<p><b>-i</b> &lt;string&gt; Input file [STDIN]</p>
<p><b>-o</b> &lt;string&gt; Output file [STDOUT]</p>
<dl> 
<dt><b>-l</b> &lt;int&gt;</dt> 
<dd>Minimum length of overlap [5]</dd> 
<dt><b>-s</b> &lt;float&gt;</dt> 
<dd>Minimum similiarity of overlap [0.90]</dd> 
<dt><b>-r</b> &lt;int&gt;</dt> 
<dd>Minimum reads to execute assembly [5]</dd> 
<dt><b>-R</b> &lt;int&gt;</dt> 
<dd>Maximum reads to execute assembly [200]</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>

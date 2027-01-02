---
title: "lprdvi(1)"
name: "lprdvi"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lprdvi/"
description: "lprdvi – send output of dvi2ps to a printer."
---

<p>lprdvi – send output of dvi2ps to a printer.</p> <h2>SYNOPSIS</h2>
<pre><code>lprdvi</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>lprdvi</b> command. This manual page was written for the Debian GNU/Linux distribution because the original command hadn't manual page.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-P<i>printer</i></b></dt> 
<dd>use <i>printer</i> for printing.</dd> 
<dt><b>-out</b></dt> 
<dd>output to standard output.</dd> 
<dt><b>-x <i>n</i></b></dt> 
<dd>add left margin <i>n</i> units.</dd> 
<dt><b>-y <i>n</i></b></dt> 
<dd>add top margin <i>n</i> units.</dd> 
<dt><b>-bikanji</b></dt> 
<dd>use printer resident fonts for Japanese.</dd> 
<dt><b>-bitmap</b></dt> 
<dd>use bitmap fonts for Japanese.</dd> 
<dt><b>-Draft</b></dt> 
<dd>not generate non-existent fonts.</dd> 
<dt><b>-fp</b></dt> 
<dd>read only printer entry from fontdesc.</dd> 
<dt><b>-fd <i>F</i></b></dt> 
<dd>use <i>F</i> as fontdesc</dd> 
<dt><b>-Nowarn</b></dt> 
<dd>not send to a printer if there is a warning.</dd> 
<dt><b>-manual</b></dt> 
<dd>set manual feed mode.</dd> 
<dt>These options should be put before options for dvi2ps.</dt> 

</dl> <h2>SEE ALSO</h2>
<p>dvi2ps(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Atsuhito Kohda &lt;kohda@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>

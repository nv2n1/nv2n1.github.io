---
title: "imp2gbs(1)"
name: "imp2gbs"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imp2gbs/"
description: "imp2gbs – general book module creation tool"
---

<p>imp2gbs – general book module creation tool</p> <h2>SYNOPSIS</h2>
<pre><code>imp2gbs [input file] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>A command line utility to convert imp (import) formatted general book into SWORD module.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o [PATH]</b></dt> 
<dd>Specify the output path, if different from the input file's.</dd> 
<dt><b>-a</b></dt> 
<dd>Create augment module. Default is to create new module.</dd> 
<dt><b>-O</b></dt> 
<dd>Overwrite entries of same key. Default is to append.</dd> 
<dt><b>-U</b></dt> 
<dd>A key filter which converts toUpper.</dd> 
<dt><b>-g</b></dt> 
<dd>A key filter which strips greek diacritics.</dd> 
<dt><b>-l [levels]</b></dt> 
<dd>A key filter which uses Pseudo-Lexicon n-level generation using first character, e.g. -l 2 Abbey -&gt; A/AB/Abbey.</dd>
</dl> <h2>Authors</h2>
<p>This manual page was written by Dmitrijs Ledkovs &lt;dmitrij.ledkov@gmail.com&gt; for Debian project but may be used by others.</p>

---
title: "vpl2mod(1)"
name: "vpl2mod"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vpl2mod/"
description: "vpl2mod – tool to convert verse per line source to SWORD module"
---

<p>vpl2mod – tool to convert verse per line source to SWORD module</p> <h2>SYNOPSIS</h2>
<pre><code>vpl2mod SOURCE PATH [0|1] [0|1]</code></pre><h2>DESCRIPTION</h2>
<p>This utility is used to create SWORD module from the verse per line formatted source. The resulting module will be saved in the path specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>[0|1] [0|1]</b></dt> 
<dd>The first option indicates whether to prepend verse references or not. The second option is to indicate whether module is NT only or not.</dd>
</dl> <h2>NOTE</h2>
<p>With no verse references source file must contain exactly 31102 lines. This is KJV verse count plus heading for the module, testament, book and chapter. An example snippet follows:</p>
<p> MODULE HEADER OLD TESTAMENT HEADER GENESIS HEADER CHAPTER 1 HEADER In the beginning...</p>
<p>This example implies there must also be a chapter 2 header, Exodus header, New Testament header, etc. If there is no text for the header, a black line must, at least, hold place.</p>
<p>With verse references, source file must simply contain any number of lines, that begin with the verse reference for which it is an entry, e.g.:</p>
<p> gen 1:0 CHPATER 1 HEADER get 1:1 In the beginning...</p> <h2>Authors</h2>
<p>This manual page was written by Dmitrijs Ledkovs &lt;dmitrij.ledkov@gmail.com&gt; for Debian project but may be used by others.</p>

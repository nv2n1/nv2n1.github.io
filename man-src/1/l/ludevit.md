---
title: "ludevit(1)"
name: "ludevit"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ludevit/"
description: "ludevít – converter from standard Slovak into L. Stúr version"
---

<p>ludevít – converter from standard Slovak into L. Stúr version</p> <h2>SYNOPSIS</h2>
<pre><code>ludevít [options][file]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the <b>ludevít</b> command.</p>
<p><b>ludevít</b> converts text from standard Slovak into the verion designed by L. Stúr.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd><b>--help</b> <p>Show help and exit.</p>  </dd> 
<dt><b>-D</b></dt> 
<dd><b>--nfkd</b> <p>Normalize the output text to NFKD unicode normalization</p>  </dd> 
<dt><b>-d</b></dt> 
<dd><b>--nfkd-hack</b> <p>Normalize the letters d and t with caron to NFKD unicode normalization, keep the rest in NFKC.</p>  </dd> 
<dt><b>-o</b><i>FILE</i></dt> 
<dd><b>--output-file=FILE</b> <p>Instead of standard output, write the translated text to the <i>FILE</i></p>  </dd>
</dl> <h2>USAGE</h2>
<p><b>ludevít</b> acts as a filter, reading by default UTF-8 encoded text from the standard input and writing UTF-8 encoded text to the standard output. Alternatively, if a file name is given as an argumet, <b>ludevít</b> will translate this file (in UTF-8 encoding).</p>
 <h2>NOTE</h2>
<p>Due to technical restrictions, the program is actually installed under the name <b>ludevit</b>.</p>
 <h2>AUTHOR</h2>
<p>Radovan Garabík &lt;garabik @ kassiopeia.juls.savba.sk&gt;</p>

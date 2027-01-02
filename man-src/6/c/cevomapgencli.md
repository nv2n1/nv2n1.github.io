---
title: "cevomapgencli(6)"
name: "cevomapgencli"
section: "6"
letter: "c"
url: "/docs/linux/man/6-cevomapgencli/"
description: "cevomapgencli – Generate a C-evo map from a template file"
---

<p><b>cevomapgencli </b>- Generate a C-evo map from a template file <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>cevomapgencli SizeIndex Seed InputFile [OutputPath]</code></pre><h2>DESCRIPTION</h2>
<p><b>cevomapgencli</b> takes a template file and generates a random map from it.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>1.</dt> 
<dd><i>SizeIndex</i> Indicates the size of the map. Valid values are 0 to 8.</dd> 
<dt>2.</dt> 
<dd><i>Seed</i> Use 0 for random seed, or specify a seed to keep output consistent (useful in debugging)</dd> 
<dt>3.</dt> 
<dd><i>InputFile</i> Name of the input Template file, with path, but excluding the extension.</dd> 
<dt>4.</dt> 
<dd><i>OutputPath</i> Optional output path. Default is to write the Map file in the working directory.</dd>
</dl> <h2>FILES</h2>
<p>/usr/share/cevomapgen/Templates/*.INI</p> <h2>EXAMPLES</h2>
<p><b>cevomapgencli</b> 8 0 Templates/Desert</p> <h2>AUTHOR</h2>
<p>Peter Blackman (peter@pblackman.plus.com)</p>

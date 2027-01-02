---
title: "simkaMinCore(1)"
name: "simkamincore"
section: "1"
letter: "s"
url: "/docs/linux/man/1-simkamincore/"
description: "simkaMinCore – comparative metagenomics method dedicated to NGS datasets"
---

<p>simkaMinCore – comparative metagenomics method dedicated to NGS datasets</p> <h2>SYNOPSIS</h2>
<pre><code>simkaMin [option]</code></pre><h2>DESCRIPTION</h2>
<p>[Distance computation options]</p>
<dl> 
<dt>sketch</dt> 
<dd>: transform datasets in small sketches of k-mers and their abundance</dd> 
<dt>distance</dt> 
<dd>: compute Jaccard and Bray-Curtis distances between sketches</dd>
</dl>
<p>[Distance matrix manipulation options]</p>
<dl> 
<dt>export</dt> 
<dd>: export distance matrices stored in binary format</dd>
</dl>
<p>[Sketch options]</p>
<dl> 
<dt>append</dt> 
<dd>: merge multiple sketch files into a single one</dd> 
<dt>info</dt> 
<dd>: list datasets contained in a sketch file</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Shayan Doust for the Debian distribution and can be used for any other usage of the program.</p>

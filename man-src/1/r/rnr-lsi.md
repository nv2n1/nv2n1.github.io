---
title: "rnr-lsi(1)"
name: "rnr-lsi"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rnr-lsi/"
description: "rnr-lsi – computes three flavors of leaf stability index for each taxon"
---

<p>rnr-lsi – computes three flavors of leaf stability index for each taxon</p> <h2>DESCRIPTION</h2>
<p>This is RnR-lsi version 1.0.1 released by Andre J. Aberer in 2021-06-07.</p>
<p>This program computes three flavors of leaf stability index for each taxon.</p>
<p>SYNTAX: rnr-lsi <b>-i</b> &lt;bootTrees&gt; <b>-n</b> &lt;runId&gt; [-w &lt;workingDir&gt;] [-h]</p>
<dl> 
 
<dd>OBLIGATORY:</dd>
</dl>
<p><b>-i</b> &lt;bootTrees&gt;</p>
<dl> 
 
<dd>A collection of bootstrap trees.</dd>
</dl>
<p><b>-n</b> &lt;runId&gt;</p>
<dl> 
 
<dd>An identifier for this run.</dd> 
 
<dd>OPTIONAL:</dd>
</dl>
<p><b>-x</b> &lt;excludeFile&gt;</p>
<dl> 
 
<dd>Prune the taxa in the file first (one taxon per line), before computing the lsi.</dd>
</dl>
<p><b>-w</b> &lt;workDir&gt;</p>
<dl> 
 
<dd>A working directory where output files are created.</dd>
</dl>
<p><b>-h</b></p>
<dl> 
 
<dd>This help file.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Nilesh Patra for the Debian distribution and can be used for any other usage of the program.</p>

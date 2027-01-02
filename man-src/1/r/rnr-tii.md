---
title: "rnr-tii(1)"
name: "rnr-tii"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rnr-tii/"
description: "rnr-tii – computes the taxonomic instability index"
---

<p>rnr-tii – computes the taxonomic instability index</p> <h2>DESCRIPTION</h2>
<p>This is RnR-tii version 1.0 released by Andre J. Aberer in 2011-10-25.</p>
<p>This program computes the taxonomic instability index.</p>
<p>SYNTAX: rnr-tii <b>-i</b> &lt;bootTrees&gt; <b>-n</b> &lt;runId&gt; [-w &lt;workingDir&gt;] [-h] [-x &lt;excludeFile&gt;]</p>
<p>OBLIGATORY: <b>-i</b> &lt;bootTrees&gt;</p>
<dl> 
 
<dd>A collection of bootstrap trees.</dd>
</dl>
<p><b>-n</b> &lt;runId&gt;</p>
<dl> 
 
<dd>An identifier for this run.</dd>
</dl>
<p>OPTIONAL <b>-z</b> &lt;z&gt;</p>
<dl> 
 
<dd>The exponent used in the TII formula. Use small values to emphasize close relationships and vice versa. DEFAULT: 2</dd>
</dl>
<p><b>-w</b> &lt;workDir&gt;</p>
<dl> 
 
<dd>A working directory where output files are created.</dd>
</dl>
<p><b>-x</b> &lt;excludeFile&gt;</p>
<dl> 
 
<dd>Exclude the taxa in this file (one taxon per line) prior to computing the TII.</dd>
</dl>
<p><b>-h</b></p>
<dl> 
 
<dd>This help file.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Nilesh Patra for the Debian distribution and can be used for any other usage of the program.</p>

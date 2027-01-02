---
title: "rnr-mast(1)"
name: "rnr-mast"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rnr-mast/"
description: "rnr-mast – computes maximum agreement trees for unrooted input sets"
---

<p>rnr-mast – computes maximum agreement trees for unrooted input sets</p> <h2>DESCRIPTION</h2>
<p>This is RnR-mast version 1.0 released by Andre J. Aberer in 2011-10-25.</p>
<p>This program computes maximum agreement trees for unrooted input sets.</p>
<p>SYNTAX: rnr-mast <b>-i</b> &lt;bootTrees&gt; <b>-n</b> &lt;runId&gt; [-w &lt;workingDir&gt;] [-h] [-a] [-x &lt;excludeFile&gt;]</p>
<p>OBLIGATORY: <b>-i</b> &lt;bootTrees&gt;</p>
<dl> 
 
<dd>A collection of bootstrap trees.</dd>
</dl>
<p><b>-n</b> &lt;runId&gt;</p>
<dl> 
 
<dd>An identifier for this run.</dd>
</dl>
<p>OPTIONAL <b>-a</b></p>
<dl> 
 
<dd>Compute all possible MAST trees. Without this flag, you will</dd> 
 
<dd>only get a few MASTs that are easy to compute. As there may be an exponential number of MASTs, use this option with care.</dd>
</dl>
<p><b>-w</b> &lt;workDir&gt;</p>
<dl> 
 
<dd>A working directory where output files are created.</dd>
</dl>
<p><b>-x</b> &lt;excludeFile&gt;</p>
<dl> 
 
<dd>Exclude the taxa in this file (one taxon per line)</dd> 
 
<dd>prior to computing the MAST. If you compute all MASTs anyway, this option is option will not be useful. However, you can use this option to speed up things.</dd>
</dl>
<p><b>-h</b></p>
<dl> 
 
<dd>This help file.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Nilesh Patra for the Debian distribution and can be used for any other usage of the program.</p>

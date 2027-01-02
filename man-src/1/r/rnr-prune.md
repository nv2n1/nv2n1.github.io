---
title: "rnr-prune(1)"
name: "rnr-prune"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rnr-prune/"
description: "rnr-prune – prunes a list of taxa from a bootstrap tree or a single tree with branch lengths"
---

<p>rnr-prune – prunes a list of taxa from a bootstrap tree or a single tree with branch lengths</p> <h2>DESCRIPTION</h2>
<p>This is RnR-prune version 1.0 released by Andre J. Aberer in 2011-10-25.</p>
<p>This program prunes a list of taxa from a bootstrap tree or a single tree with branch lengths (such as a best-known ML/MP-tree).</p>
<p>SYNTAX: rnr-prune [-i &lt;bootTrees&gt; | <b>-t</b> &lt;treeFile&gt;] <b>-x</b> &lt;excludeFile&gt; <b>-n</b> &lt;runId&gt; [-w &lt;workingDir&gt;] [-h]</p>
<dl> 
 
<dd>OBLIGATORY:</dd>
</dl>
<p><b>-x</b> &lt;excludeFile&gt;</p>
<dl> 
 
<dd>A list of taxa (one taxon per line) to prune from either the bootstrap trees or the single best-known tree.</dd>
</dl>
<p><b>-i</b> &lt;bootTrees&gt;</p>
<dl> 
 
<dd>A collection of bootstrap trees.</dd>
</dl>
<p><b>-t</b> &lt;treeFile&gt;</p>
<dl> 
 
<dd>A single tree with branch lengths. Use either this flag or the <b>-i</b> flag.</dd>
</dl>
<p><b>-n</b> &lt;runId&gt;</p>
<dl> 
 
<dd>An identifier for this run.</dd> 
 
<dd>OPTIONAL:</dd>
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

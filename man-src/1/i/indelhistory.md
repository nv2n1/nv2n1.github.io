---
title: "indelHistory(1)"
name: "indelhistory"
section: "1"
letter: "i"
url: "/docs/linux/man/1-indelhistory/"
description: "indelHistory – Obtain an \"indel history\" for an alignment and write it to a file"
---

<p>indelHistory – Obtain an &quot;indel history&quot; for an alignment and write it to a file</p> <h2>DESCRIPTION</h2>
<p>Obtain an &quot;indel history&quot; for an alignment and write it to a file describing insertions and deletions in all species using a compact format. The specified alignment may either contain sequences corresponding only to leaves of the specified tree, in which case an indel history will be inferred using a simple parsimony algorithm, or it may contain sequences for all nodes in the tree, in which case the indel history will simply be extracted from the file.</p> <h2>OPTIONS</h2>
<p><b>--msa-format</b>, <b>-i</b> FASTA|MAF|SS|....</p>
<dl> 
 
<dd>Read alignment in specified file format (default FASTA).</dd>
</dl>
<p><b>--output-alignment</b>, <b>-A</b></p>
<dl> 
 
<dd>Instead of a summary of indels only, output an alignment in FASTA format of sequences for all ancestral and leaf nodes.</dd>
</dl>
<p><b>--read-history</b>, <b>-H</b> &lt;fname&gt; Read an indel history directly from the specified file. Useful for debugging. The alignment and tree arguments are not required;</p>
<dl> 
 
<dd>however in an alignment is given with <b>--read-history</b> and <b>--output-alignment</b>, then actual bases can be output for leaf species.</dd>
</dl>
<p><b>--ia-names</b>, <b>-I</b></p>
<dl> 
 
<dd>Assume ancestral sequences in alignment.fa are named according to the convention used by Mathieu Blanchette's inferAncestors program, e.g., &quot;RAT+MOUSE+RABBIT+&quot; for the last common ancestor of &quot;rat&quot;, &quot;mouse&quot;, and &quot;rabbit&quot;.</dd>
</dl>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Display this help message.</dd>
</dl>

---
title: "summarize-ancestors(1)"
name: "summarize-ancestors"
section: "1"
letter: "s"
url: "/docs/linux/man/1-summarize-ancestors/"
description: "summarize-ancestors – Construct alignments with internal sequences for labeled nodes in query tree."
---

<p><b>summarize-ancestors</b> - Construct alignments with internal sequences for labeled nodes in query tree.</p> <h2>SYNOPSIS</h2>
<pre><code>summarize-ancestors alignment -A fastas1 -T trees1 [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Construct alignments with internal sequences for labeled nodes in query tree.</p> <h2>GENERAL OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>produces help message</dd> 
<dt><b>-V</b>, <b>–verbose</b></dt> 
<dd>[=arg(=1)] Show more log messages on stderr.</dd>
</dl> <h2>INPUT OPTIONS:</h2>
<dl> 
<dt><b>-A</b> <i>arg</i>, <b>–alignments</b> <i>arg</i></dt> 
<dd>File of alignment samples</dd> 
<dt><b>-T</b> <i>arg</i>, <b>–trees</b> <i>arg</i></dt> 
<dd>File of corresponding tree samples</dd> 
<dt><b>-x</b> <i>arg</i> (=10), <b>–subsample</b> <i>arg</i> (=10)</dt> 
<dd>factor by which to sub-sample trees</dd> 
<dt><b>-m</b> <i>arg</i> (=500), <b>–max</b> <i>arg</i> (=500)</dt> 
<dd>Thin (alignment,tree) pairs down to this number of samples.</dd>
</dl> <h2>ANCESTOR QUERY OPTIONS:</h2>
<dl> 
<dt><b>-n</b> <i>arg</i>, <b>–nodes</b> <i>arg</i></dt> 
<dd>Newick tree with labelled ancestors</dd> 
<dt><b>-g</b> <i>arg</i>, <b>–groups</b> <i>arg</i></dt> 
<dd>File with named groups</dd> 
<dt><b>–nodes-min</b> <i>arg</i> (=0.34)</dt> 
<dd>Minimum fraction to include a node.</dd> 
<dt><b>–groups-min</b> <i>arg</i> (=0.34)</dt> 
<dd>Minimum fraction to include a group.</dd>
</dl> <h2>EXAMPLES:</h2>
<p>Add ancestral sequences to summary alignment:</p>
<dl> 
 
<dd> <pre>% summarize-ancestors summary.fasta -A C1.P1.fastas -T C1.trees --nodes query.tree --groups query.tree
    </pre> </dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>

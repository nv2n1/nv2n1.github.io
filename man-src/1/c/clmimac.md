---
title: "clmimac(1)"
name: "clmimac"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clmimac/"
description: "clm_imac – Interpret Matrices (c.q. MCL iterands output by mcl) As Clusterings."
---

<p>clm_imac – Interpret Matrices (c.q. MCL iterands output by <b>mcl</b>) As Clusterings.</p>
<p>clmimac is not in actual fact a program. This manual page documents the behaviour and options of the clm program when invoked in mode <i>imac</i>. The options <b>-h</b>, <b>--apropos</b>, <b>--version</b>, <b>-set</b>, <b>--nop</b> are accessible in all <b>clm</b> modes. They are described in the <b>clm</b> manual page.</p> <h2>SYNOPSIS</h2>
<p>clm imac -imx &lt;fname&gt; [options]</p><p>clm imac -imx fname (input file) [-o fname (name/stem for output)] [-dag fname (output DAG)] [-overlap str (overlap mode)] [-sort str (size|revsize|lex|none)] [-strict num (in 0..1)] [-h (print synopsis, exit)] [--apropos (print synopsis, exit)] [--version (print version, exit)]</p><h2>DESCRIPTION</h2><p>Use <b>clm imac</b> to interpret matrices (as clusterings) output by <b>mcl</b> using <b>mcl</b>'s <b>-dump</b> <b>ite</b> option.</p>
<p>Use <b>clm imac</b> only if you have a special reason; the normal usage of <b>mcl</b> is to do multiple runs for varying <b>-I</b> parameters and use the clusterings output by <b>mcl</b> itself. One reason is if you are interested in clusterings with overlap; early MCL iterands generally induce clusterings possessing overlap. Another reason is to investigate how the cluster structure associated with the MCL process evolves over time.</p> <h2>OPTIONS</h2><p> <br/> <b>-imx</b> fname (<i>input file</i>) <br/> The input file is presumably an MCL iterand resulting from the mcl option <b>-dump</b> <b>ite</b>. <br/>
</p>
<p> <br/> <b>-strict</b> num (<i>in 0..1</i>) <br/> Higher values (up until 1) will thin out the DAG constructed by <b>clm imac</b>. The default value is 0.00001, yielding the full DAG. <br/>
</p>
<p> <br/> <b>-o</b> fname (<i>file name/stem</i>) <br/> Write to file named <i>fname</i>. <br/>
</p>
<p> <br/> <b>-dag</b> fname (<i>output DAG</i>) <br/> Write the DAG (directed acyclic graph) constructed from the input to file. This DAG is constructed according to the structure associated with diagonally positive semi-definite matrices as described in the PhD thesis <i>Graph clustering by flow simulation</i>. Consult <b>mclfamily(7)</b> for references. <br/>
</p>
<p> <br/> <b>-sort</b> str (<i>size|revsize|lex|none</i>) <br/> Sort the clusters either by increasing size, decreasing size, lexicographically by the indices they contain, or use the clustering exactly as obtained from the interpretation routine. <br/>
</p>
<p> <br/> <b>-overlap</b> mode (<i>overlap mode</i>) <br/> With <i>mode</i> set to <i>cut</i>, remove any overlap by allocating the nodes in overlap to the first cluster in which they were found. Mode <i>keep</i> leaves overlap unchanged, and mode <i>split</i> results in overlapping parts excised and introduced as clusters in their own right. <br/>
</p> <h2>AUTHOR</h2><p>Stijn van Dongen.</p> <h2>SEE ALSO</h2><p><b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>

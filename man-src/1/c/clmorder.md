---
title: "clmorder(1)"
name: "clmorder"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clmorder/"
description: "clm_order – reorder clusterings conformal to inclusion structure"
---

<p>clm_order – reorder clusterings conformal to inclusion structure</p>
<p>clmorder is not in actual fact a program. This manual page documents the behaviour and options of the clm program when invoked in mode <i>order</i>. The options <b>-h</b>, <b>--apropos</b>, <b>--version</b>, <b>-set</b>, <b>--nop</b> are accessible in all <b>clm</b> modes. They are described in the <b>clm</b> manual page.</p> <h2>SYNOPSIS</h2>
<pre><code>clm order [-prefix &lt;string&gt; (file multiplex prefix)] [-o &lt;fname&gt; (concatenated output in single file)] &lt;cluster|stack&gt;+</code></pre><h2>DESCRIPTION</h2><p>Given a set of input clusterings <b>clm order</b> first transform it into a stack of strictly nesting clusterings. It does this by splitting clusters where necessary. It then reorders the coarsest (i.e. level-one) clustering, from large to small clusters. After that it reorders the second coarsest clustering conformally such that the first batch among its reordered clusters covers the level-one largest cluster, the second batch covers the level-one second largest cluster, and so on. Within these constraints, each batch of second-level clusters (corresponding to a single first-level cluster) is again ordered from larger to smaller clusters. This process is applied recursively throughout the entire stack of input clusters.</p>
<p>The input can be specified in multiple files, and a single file may contain multiple clusterings. The output is by default written as a concatenation of matrix files, the so-called stack format. Use the <b>-o</b> option to specify the output file. The stacked format can be converted to Newick format using <b>mcxdump(1)</b>. The output can be written to multiple files, one for each projected clustering, by using the <b>-prefix</b> option. By example, <b>-prefix</b> <b>P</b> leads to output in files named P1<b>, P2</b>, ..PN<b>, where N</b> is the number of clusters in the input, P1<b> is the</b> <b>most fine-grained ordered clustering, and PN</b> is the coarsest clustering.</p> <h2>OPTIONS</h2><p> <br/> <b>-prefix</b> (<i>&lt;string&gt;</i>) <br/> <br/> <br/> <b>-o</b> (<i>&lt;fname&gt;</i>) <br/> <br/> <br/> As described above. <br/>
</p> <h2>AUTHOR</h2><p>Stijn van Dongen.</p> <h2>SEE ALSO</h2><p><b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>

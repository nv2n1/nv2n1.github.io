---
title: "clmvol(1)"
name: "clmvol"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clmvol/"
description: "clm_vol – compute volatile nodes from a set of clusterings"
---

<p>clm_vol – compute volatile nodes from a set of clusterings</p>
<p>clmvol is not in actual fact a program. This manual page documents the behaviour and options of the clm program when invoked in mode <i>vol</i>. The options <b>-h</b>, <b>--apropos</b>, <b>--version</b>, <b>-set</b>, <b>--nop</b> are accessible in all <b>clm</b> modes. They are described in the <b>clm</b> manual page.</p> <h2>SYNOPSIS</h2>
<pre><code>clm vol [-o fname (output file)] [-imx fname (read network)] [--self (include self-comparisons)] [-write-rcl fname (write rcl network)] &lt;cl file&gt;+</code></pre><h2>DESCRIPTION</h2><p><b>clm vol</b> computes a score for each node, which is expressed as a promille. The output is in the form of a matrix containing a single column. The score inversely correlates with what is deemed to be volatile behaviour. For all pairs of clusterings the set of all intersections is computed, and these are considered in turn.</p>
<p>The list of cluster files can be split in two parts by inserting a double hyphen (--<b>) inbetween the parts. Comparisons will be between all pairs</b> <b>where one clustering is in the first part and the other clustering is in the</b> <b>second part.</b></p> <h2>AUTHOR</h2><p>Stijn van Dongen.</p> <h2>OPTIONS</h2><p> <br/> <b>-o</b> fname (<i>output file</i>) <br/> <br/>
</p>
<p> <br/> <b>-imx</b> fname (<i>read network</i>) <br/> <br/>
</p>
<p> <br/> <b>-write-rcl</b> fname (<i>write rcl network</i>) <br/> <br/> <br/> <b>--self</b> (<i>include self-comparisons</i>) <br/> <br/> <br/> Specifying the file name causes the Restricted Contingency Linkage network to be computed and saved to that file. If <b>--self</b> is specified each clusters is compared to itself as well as to other clusterings, effectively incorporating the standard cluster co-ocurrence edge weight as a contribution to the RCL network. <br/>
</p> <h2>SEE ALSO</h2><p><b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>

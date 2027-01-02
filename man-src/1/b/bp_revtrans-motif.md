---
title: "bp_revtrans-motif(1)"
name: "bp_revtrans-motif"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_revtrans-motif/"
description: "bp_revtrans-motif – Reverse translate a Profam-like protein motif"
---

<p>bp_revtrans-motif – Reverse translate a Profam-like protein motif</p> <h2>VERSION</h2>
<p>Version 0.01</p> <h2>SYNOPSIS</h2>
<p>From a file:</p><pre><code>    bp_revtrans-motif.pl -i motifs.txt</code></pre><p>Using pipes:</p><pre><code>   bp_revtrans-motif.pl &lt; motifs.txt &gt; output.txt</code></pre><p>Using interactively at the command prompt:</p><pre><code>   $ bp_revtrans-motif.pl
   MAAEEL[VIKP]
   1.   ATGGCNGCNGARGARYTNVHN
   [^P]H(IW){2,3}
   2.   NDNCAY(ATHTGG){2,3}</code></pre><h2>DESCRIPTION</h2>
<p>This script takes a protein motif as input and returns a degenerate oligonucleotide sequence corresponding to it. The main reason for doing this is to design degenerate primers that amplify a given sequence pattern.</p>
<p>The input motif consists of a string of one-letter residues, with any of the following syntactic elements:</p>
<dl> 
<dt><b>[...]</b> : Redundant position.</dt> 
<dd>A position in which more than one residue is allowed. Example:  <pre>    [TS]YW[RKSD]
     ^^    ^^^^
    </pre> </dd> 
<dt><b>[^...]</b> : Negated position.</dt> 
<dd>A position in which any residue is allowed, saved for those between brackets. Example:  <pre>    [^PW]MK[LAE]
      ^^
    </pre> </dd> 
<dt><b>(...){n,m,...}</b> : Repeated motif.</dt> 
<dd>A motif that is repeated <b>n</b> or <b>m</b> times. It can have any of the previous syntactic elements. Example:  <pre>    A[SN]C(TXX){2,4,8}
           ^^^
    </pre> </dd>
</dl>
<p>The allowed letters are those that correspond to the 20 natural aminoacids, plus:</p>

<pre>    B = N + D
    Z = Q + E
    X = All
</pre> <h2>OPTIONS</h2> <h3><b>-i input-file</b>:</h3>
<p>A file with a list of motifs to reverse translate.</p> <h3><b>-h</b></h3>
<p>Display this help message.</p> <h2>AUTHOR</h2>
<p>Bruno Vecchi, &quot;vecchi.b at gmail.com&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;vecchi.b at gmail.com&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 Bruno Vecchi, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

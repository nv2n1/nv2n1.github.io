---
title: "PDL::CCS::Ops(3)"
name: "pdl-ccs-ops"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-ccs-ops/"
description: "PDL::CCS::Ops – Low-level binary operations for compressed storage sparse PDLs"
---

<p>PDL::CCS::Ops – Low-level binary operations for compressed storage sparse PDLs</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL;
 use PDL::CCS::Utils;
 ##---------------------------------------------------------------------
 ## ... stuff happens</code></pre><h2>FUNCTIONS</h2> <h3>ccs_binop_align_block_mia</h3>
<pre> Signature: (
    indx ixa(Ndims,NnzA); indx ixb(Ndims,NnzB); indx    istate(State);
    indx [o]nzai(NnzC);   indx [o]nzbi(NnzC);   indx [o]ostate(State);
    )
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($nzai, $nzbi, $ostate) = ccs_binop_align_block_mia($ixa, $ixb, $istate);
 ccs_binop_align_block_mia($ixa, $ixb, $istate, $nzai, $nzbi, $ostate);    # all arguments given
 ($nzai, $nzbi, $ostate) = $ixa-&gt;ccs_binop_align_block_mia($ixb, $istate); # method call
 $ixa-&gt;ccs_binop_align_block_mia($ixb, $istate, $nzai, $nzbi, $ostate);
</pre>
<p>Partially aligns a pair of lexicographically sorted index-vector lists $ixa() and $ixb(), e.g. for block-wise incremental computation of binary operations over sparse index-encoded PDLs, assuming missing indices correspond to annihilators.</p>
<p>On return, the vectors $nzai and $nzbi hold indices into &quot;NnzA&quot; and &quot;NnzB&quot; respectively, and are constructed such that:</p>

<pre> ($ixa(,$nzai-&gt;slice(&quot;0:$nzci_max&quot;)) == $ixb(,$nzbi-&gt;slice(&quot;0:$nzci_max&quot;))
</pre>
<p>At most &quot;NnzC&quot; alignments are performed, and alignment ceases as soon as any of the PDLs $ixa(), $ixb(), $nzai(), or $nzbi() has been exhausted.</p>
<p>The parameters $istate() and $ostate() hold the state of the algorithm, for incremental block-wise computation at the perl level. Each state PDL is a 7-element PDL containing the following values:</p>

<pre> INDEX LABEL       DESCRIPTION
 -----------------------------------------------------------------------
   0   nnzai       minimum offset in NnzA of current $ixa() value
   1   nnzai_nxt   minimum offset in NnzA of next $ixa() value
   2   nnzbi       minimum offset in NnzB of current $ixb() value
   3   nnzbi_nxt   minimum offset in NnzB of next $ixb() value
   4   nnzci       minimum offset in NnzC of current ($ixa(),$ixb()) value pair
   5   nnzci_nxt   minimum offset in NnzC of next ($ixa(),$ixb()) value pair
   6   cmpval      3-way comparison value for current ($ixa(),$ixb()) value pair
</pre>
<p>For computation of the first block, $<b>istate()</b> can be safely set to &quot;zeroes(long,7)&quot;.</p>
<p>Repetitions may occur in input index PDLs $ixa() and $ixb(). If an index-match occurs on such a &quot;run&quot;, <i>all pairs</i> of matching values are added to the output PDLs.</p>
<p>All alignments have been performed if:</p>

<pre> $ostate(0)==$NnzA &amp;&amp; $ostate(1)==$NnzB
</pre>
<p><b>WARNING:</b> this alignment method ignores index-vectors which are not present in <i>both</i> $ixa() and $ixb(), which is a Good Thing if your are feeding the aligned values into an operation for which missing values are annihilators:</p>

<pre> $missinga * $bval     == ($missinga * $missingb)  for each $bval \in $b, and
 $aval     * $missingb == ($missinga * $missingb)  for each $aval \in $a
</pre>
<p>This ought to be the case for all operations if missing values are &quot;BAD&quot; (see PDL::Bad), but might cause unexpected results if e.g. missing values are zero and the operation in question is addition.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_binop_align_block_mia&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Perl by Larry Wall.</p>
<p>PDL by Karl Glazebrook, Tuomas J. Lukka, Christian Soeller, and others.</p> <h2>KNOWN BUGS</h2>
<p>No support for (pseudo)-threading.</p> <h2>AUTHOR</h2>
<p>Bryan Jurish &lt;moocow@cpan.org&gt;</p> <h3>Copyright Policy</h3>
<p>All other parts Copyright (C) 2007-2024, Bryan Jurish. All rights reserved.</p>
<p>This package is free software, and entirely without warranty. You may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/3-pdl/">PDL</a></b>(3perl)</p>

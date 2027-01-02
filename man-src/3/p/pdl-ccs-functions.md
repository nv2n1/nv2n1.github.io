---
title: "PDL::CCS::Functions(3)"
name: "pdl-ccs-functions"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-ccs-functions/"
description: "PDL::CCS::Functions – Useful perl-level functions for PDL::CCS"
---

<p>PDL::CCS::Functions – Useful perl-level functions for PDL::CCS</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL;
 use PDL::CCS::Functions;
 ##---------------------------------------------------------------------
 ## ... stuff happens</code></pre><h2>Decoding</h2> <h3>ccs_decode</h3>
<pre>  Signature: (indx whichnd(Ndims,Nnz); nzvals(Nnz); missing(); \@Dims; [o]a(@Dims))
</pre>
<p>Decode a CCS-encoded matrix (no dataflow).</p> <h2>Scalar Operations</h2>
<p>Scalar operations can be performed in parallel directly on $nzvals (and if applicable on $missing as well):</p>

<pre> $c = 42;
 $nzvals2 = $nzvals  + $c;        $missing2 = $missing  + $c;
 $nzvals2 = $nzvals  - $c;        $missing2 = $missing  - $c;
 $nzvals2 = $nzvals  * $c;        $missing2 = $missing  * $c;
 $nzvals2 = $nzvals  / $c;        $missing2 = $missing  / $c;
 $nzvals2 = $nzvals ** $c;        $missing2 = $missing ** $c;
 $nzvals2 = log($nzvals);         $missing2 = log($missing);
 $nzvals2 = exp($nzvals);         $missing2 = exp(missing);
 $nzvals2 = $nzvals-&gt;and2($c,0);  $missing2 = $missing-&gt;and($c,0);
 $nzvals2 = $nzvals-&gt;or2($c,0);   $missing2 = $missing-&gt;or2($c,0);
 $nzvals2 = $nzvals-&gt;not();       $missing2 = $missing-&gt;not();
</pre>
<p>Nothing prevents scalar operations from producing new &quot;missing&quot; values (e.g. $nzvals*0), so you might want to re-encode your compressed data after applying the operation.</p> <h2>Vector Operations</h2> <h3>ccs_OP_vector_mia</h3>
<pre>  Signature: (indx whichDimV(Nnz); nzvals(Nnz); vec(V); [o]nzvals_out(Nnz))
</pre>
<p>A number of row- and column-vector operations may be performed directly on encoded Nd-PDLs, without the need for decoding to a (potentially huge) dense temporary. These operations assume that &quot;missing&quot; values are annihilators with respect to the operation in question, i.e. that it holds for all $x in $vec that:</p>

<pre> ($missing __OP__ $x) == $missing
</pre>
<p>This is in line with the usual PDL semantics if your $missing value is &quot;BAD&quot;, but may produce unexpected results when e.g. adding a vector to a sparse PDL with $missing==0. If you really need to do something like the latter, then you're probably better off decoding to a dense PDL anyway.</p>
<p>Predefined function names for encoded-PDL vector operations are all of the form: &quot;ccs_${OPNAME}_ma&quot;, where ${OPNAME} is the base name of the operation:</p>

<pre> plus       ##-- addition
 minus      ##-- subtraction
 mult       ##-- multiplication (NOT matrix-multiplication)
 divide     ##-- division
 modulo     ##-- modulo
 power      ##-- potentiation
 gt         ##-- greater-than
 ge         ##-- greater-than-or-equal
 lt         ##-- less-than
 le         ##-- less-than-or-equal
 eq         ##-- equality
 ne         ##-- inequality
 spaceship  ##-- 3-way comparison
 and2       ##-- binary AND
 or2        ##-- binary OR
 xor        ##-- binary XOR
 shiftleft  ##-- left-shift
 shiftright ##-- right-shift
</pre> <h3>\&amp;CODE = ccs_binop_vector_mia($opName, \&amp;PDLCODE);</h3>
<p>Returns a generic vector-operation subroutine which reports errors as $opName and uses \&amp;PDLCODE to perform underlying computation.</p> <h2>Sorting</h2> <h3>ccs_qsort</h3>
<pre>  Signature: (indx which(Ndims,Nnz); nzvals(Nnz); missing(); Dim0(); indx [o]nzix(Nnz); indx [o]nzenum(Nnz))
</pre>
<p>Underlying guts for <b>PDL::CCS::Nd::qsort()</b> and <b>PDL::CCS::Nd::qsorti()</b>. Given a set of $Nnz items $i each associated with a vector-key &quot;$which(:,$i)&quot; and a value $nzvals($i), returns a vector of $Nnz item indices $nzix() such that &quot;$which(:,$nzix)&quot; is vector-sorted in ascending order and &quot;$nzvals(:,$nzix)&quot; are sorted in ascending order for each unique key-vector in $which(), and an enumeration $nzenum() of items for each unique key-vector in terms of the sorted data: $nzenum($j) is the logical position of the item $nzix($j).</p>
<p>If $missing and $Dim0 are defined, items &quot;$i=$nzix($j)&quot; with values &quot;$nzvals($i) &gt; $missing&quot; will be logically enumerated at the end of the range [0,$Dim0-1] and there will be a gap between $nzenum() values for a $which()-key with fewer than $Dim0 instances; otherwise $<b>nzenum()</b> values will be enumerated in ascending order starting from 0.</p>
<p>For an unsorted index+value dataset &quot;($which0,$nzvals0)&quot; with</p>

<pre> ($nzix,$nzenum) = ccs_qsort($which0(&quot;1:-1,&quot;),$nzvals0,$missing,$which0(&quot;0,&quot;)-&gt;max+1)
</pre>
<p><b>qsort()</b> can be implemented as:</p>

<pre> $which  = $nzenum(&quot;*1,&quot;)-&gt;glue(0,$which0(&quot;1:-1,&quot;)-&gt;dice_axis(1,$nzix));
 $nzvals = $nzvals0-&gt;index($nzix);
</pre>
<p>and <b>qsorti()</b> as:</p>

<pre> $which  = $nzenum(&quot;*1,&quot;)-&gt;glue(0,$which0(&quot;1:-1,&quot;)-&gt;dice_axis(1,$nzix));
 $nzvals = $which0(&quot;(0),&quot;)-&gt;index($nzix);
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Perl by Larry Wall.</p>
<p>PDL by Karl Glazebrook, Tuomas J. Lukka, Christian Soeller, and others.</p> <h2>AUTHOR</h2>
<p>Bryan Jurish &lt;moocow@cpan.org&gt;</p> <h3>Copyright Policy</h3>
<p>Copyright (C) 2007-2024, Bryan Jurish. All rights reserved.</p>
<p>This package is free software, and entirely without warranty. You may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/3-pdl/">PDL</a></b>(3perl), <b>PDL::CCS::Nd</b>(3perl),</p>

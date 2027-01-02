---
title: "PDL::CCS::MatrixOps(3)"
name: "pdl-ccs-matrixops"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-ccs-matrixops/"
description: "PDL::CCS::MatrixOps – Low-level matrix operations for compressed storage sparse PDLs"
---

<p>PDL::CCS::MatrixOps – Low-level matrix operations for compressed storage sparse PDLs</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL;
 use PDL::CCS::MatrixOps;
 ##---------------------------------------------------------------------
 ## ... stuff happens</code></pre><h2>FUNCTIONS</h2> <h3>ccs_matmult2d_sdd</h3>
<pre> Signature: (
    indx ixa(Two=2,NnzA); nza(NnzA); missinga();
    b(O,M);
    zc(O);
    [o]c(O,N)
    ; PDL_Indx sizeN)
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> $c = ccs_matmult2d_sdd($ixa, $nza, $missinga, $b, $zc, $sizeN);
 ccs_matmult2d_sdd($ixa, $nza, $missinga, $b, $zc, $c, $sizeN);  # all arguments given
 $c = $ixa-&gt;ccs_matmult2d_sdd($nza, $missinga, $b, $zc, $sizeN); # method call
 $ixa-&gt;ccs_matmult2d_sdd($nza, $missinga, $b, $zc, $c, $sizeN);
</pre>
<p>Two-dimensional matrix multiplication of a sparse index-encoded PDL $a() with a dense pdl $b(), with output to a dense pdl $c().</p>
<p>The sparse input PDL $a() should be passed here with 0th dimension &quot;M&quot; and 1st dimension &quot;N&quot;, just as for the built-in <b>PDL::Primitive::matmult()</b>.</p>
<p>&quot;Missing&quot; values in $a() are treated as $<b>missinga()</b>, which shouldn't be BAD or infinite, but otherwise ought to be handled correctly. The input pdl $<b>zc()</b> is used to pass the cached contribution of a $<b>missinga()</b>-row (&quot;M&quot;) to an output column (&quot;O&quot;), i.e.</p>

<pre> $zc = ((zeroes($M,1)+$missinga) x $b)-&gt;flat;
</pre>
<p>$SIZE(Two) must be 2.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_matmult2d_sdd&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>ccs_matmult2d_zdd</h3>
<pre> Signature: (
    indx ixa(Two=2,NnzA); nza(NnzA);
    b(O,M);
    [o]c(O,N)
    ; PDL_Indx sizeN)
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> $c = ccs_matmult2d_zdd($ixa, $nza, $b, $sizeN);
 ccs_matmult2d_zdd($ixa, $nza, $b, $c, $sizeN);  # all arguments given
 $c = $ixa-&gt;ccs_matmult2d_zdd($nza, $b, $sizeN); # method call
 $ixa-&gt;ccs_matmult2d_zdd($nza, $b, $c, $sizeN);
</pre>
<p>Two-dimensional matrix multiplication of a sparse index-encoded PDL $a() with a dense pdl $b(), with output to a dense pdl $c().</p>
<p>The sparse input PDL $a() should be passed here with 0th dimension &quot;M&quot; and 1st dimension &quot;N&quot;, just as for the built-in <b>PDL::Primitive::matmult()</b>.</p>
<p>&quot;Missing&quot; values in $a() are treated as zero. $SIZE(Two) must be 2.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_matmult2d_zdd&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>ccs_vnorm</h3>
<pre> Signature: (
    indx acols(NnzA); avals(NnzA);
    float+ [o]vnorm(M);
    ; PDL_Indx sizeM=&gt;M)
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> $vnorm = ccs_vnorm($acols, $avals, $sizeM);
 ccs_vnorm($acols, $avals, $vnorm, $sizeM);  # all arguments given
 $vnorm = $acols-&gt;ccs_vnorm($avals, $sizeM); # method call
 $acols-&gt;ccs_vnorm($avals, $vnorm, $sizeM);
</pre>
<p>Computes the Euclidean lengths of each column-vector $a(i,*) of a sparse index-encoded pdl $a() of logical dimensions (M,N), with output to a dense piddle $<b>vnorm()</b>. &quot;Missing&quot; values in $a() are treated as zero, and $<b>acols()</b> specifies the (unsorted) indices along the logical dimension M of the corresponding non-missing values in $<b>avals()</b>. This is basically the same thing as:</p>

<pre> $vnorm = ($a**2)-&gt;xchg(0,1)-&gt;sumover-&gt;sqrt;
</pre>
<p>... but should be must faster to compute for sparse index-encoded piddles.</p>
<p>Broadcasts over its inputs.</p>
<p><b>ccs_vnorm()</b> always clears the bad-status flag on $<b>vnorm()</b>.</p> <h3>ccs_vcos_zdd</h3>
<pre>  Signature: (
    indx ixa(2,NnzA); nza(NnzA);
    b(N);
    float+ [o]vcos(M);
    float+ [t]anorm(M);
    PDL_Indx sizeM=&gt;M;
  )
</pre>
<p>Computes the vector cosine similarity of a dense row-vector $b(N) with respect to each column $a(i,*) of a sparse index-encoded PDL $a() of logical dimensions (M,N), with output to a dense piddle $vcos(M). &quot;Missing&quot; values in $a() are treated as zero, and magnitudes for $a() are passed in the optional parameter $<b>anorm()</b>, which will be implicitly computed using ccs_vnorm if the $<b>anorm()</b> parameter is omitted or empty. This is basically the same thing as:</p>

<pre> $anorm //= ($a**2)-&gt;xchg(0,1)-&gt;sumover-&gt;sqrt;
 $vcos    = ($a * $b-&gt;slice(&quot;*1,&quot;))-&gt;xchg(0,1)-&gt;sumover / ($anorm * ($b**2)-&gt;sumover-&gt;sqrt);
</pre>
<p>... but should be must faster to compute.</p>
<p>Output values in $<b>vcos()</b> are cosine similarities in the range [-1,1], except for zero-magnitude vectors which will result in NaN values in $<b>vcos()</b>. If you need non-negative distances, follow this up with a:</p>

<pre> $vcos-&gt;minus(1,$vcos,1)
 $vcos-&gt;inplace-&gt;setnantobad-&gt;inplace-&gt;setbadtoval(0); ##-- minimum distance for NaN values
</pre>
<p>to get distances values in the range [0,2]. You can use PDL threading to batch-compute distances for multiple $b() vectors simultaneously:</p>

<pre>  $bx   = random($N, $NB);                   ##-- get $NB random vectors of size $N
  $vcos = ccs_vcos_zdd($ixa,$nza, $bx, $M);  ##-- $vcos is now ($M,$NB)
</pre>
<p><b>ccs_vcos_zdd()</b> always clears the bad status flag on the output piddle $vcos.</p> <h3>_ccs_vcos_zdd</h3>
<pre> Signature: (
    indx ixa(Two=2,NnzA); nza(NnzA);
    b(N);
    float+ anorm(M);
    float+ [o]vcos(M);)
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> $vcos = _ccs_vcos_zdd($ixa, $nza, $b, $anorm);
 _ccs_vcos_zdd($ixa, $nza, $b, $anorm, $vcos);  # all arguments given
 $vcos = $ixa-&gt;_ccs_vcos_zdd($nza, $b, $anorm); # method call
 $ixa-&gt;_ccs_vcos_zdd($nza, $b, $anorm, $vcos);
</pre>
<p>Guts for <b>ccs_vcos_zdd()</b>, with slightly different calling conventions.</p>
<p>Broadcasts over its inputs.</p>
<p>Always clears the bad status flag on the output piddle $vcos.</p> <h3>ccs_vcos_pzd</h3>
<pre> Signature: (
    indx aptr(Nplus1); indx acols(NnzA); avals(NnzA);
    indx brows(NnzB);                     bvals(NnzB);
    anorm(M);
    float+ [o]vcos(M);)
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> $vcos = ccs_vcos_pzd($aptr, $acols, $avals, $brows, $bvals, $anorm);
 ccs_vcos_pzd($aptr, $acols, $avals, $brows, $bvals, $anorm, $vcos);  # all arguments given
 $vcos = $aptr-&gt;ccs_vcos_pzd($acols, $avals, $brows, $bvals, $anorm); # method call
 $aptr-&gt;ccs_vcos_pzd($acols, $avals, $brows, $bvals, $anorm, $vcos);
</pre>
<p>Computes the vector cosine similarity of a sparse index-encoded row-vector $b() of logical dimension (N) with respect to each column $a(i,*) a sparse Harwell-Boeing row-encoded PDL $a() of logical dimensions (M,N), with output to a dense piddle $vcos(M). &quot;Missing&quot; values in $a() are treated as zero, and magnitudes for $a() are passed in the obligatory parameter $<b>anorm()</b>. Usually much faster than <b>ccs_vcos_zdd()</b> if a CRS pointer over logical dimension (N) is available for $a().</p>
<p>Broadcasts over its inputs.</p>
<p><b>ccs_vcos_pzd()</b> always clears the bad status flag on the output piddle $vcos.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Perl by Larry Wall.</p>
<p>PDL by Karl Glazebrook, Tuomas J. Lukka, Christian Soeller, and others.</p> <h2>KNOWN BUGS</h2>
<p>We should really implement matrix multiplication in terms of inner product, and have a good sparse-matrix only implementation of the former.</p> <h2>AUTHOR</h2>
<p>Bryan Jurish &lt;moocow@cpan.org&gt;</p> <h3>Copyright Policy</h3>
<p>All other parts Copyright (C) 2009-2024, Bryan Jurish. All rights reserved.</p>
<p>This package is free software, and entirely without warranty. You may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/3-pdl/">PDL</a></b>(3perl)</p>

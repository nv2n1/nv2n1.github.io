---
title: "PDL::CCS::Compat(3)"
name: "pdl-ccs-compat"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-ccs-compat/"
description: "PDL::CCS::Compat – Backwards-compatibility module for PDL::CCS"
---

<p>PDL::CCS::Compat – Backwards-compatibility module for PDL::CCS</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL;
 use PDL::CCS::Compat;
 ##-- source pdl
 $a = random($N=8,$M=7);
 ##---------------------------------------------------------------------
 ## Non-missing value counts
 $nnz    = $a-&gt;flat-&gt;nnz;         ##-- "missing" == 0
 $nnaz   = $a-&gt;flat-&gt;nnza(1e-6);  ##-- "missing" ~= 0
 #$ngood = $a-&gt;ngood;             ##-- "missing" == BAD (see PDL::Bad)
 ##---------------------------------------------------------------------
 ## CCS Encoding
 ($ptr,$rowids,$vals) = ccsencode_nz ($a);             # missing == 0
 ($ptr,$rowids,$vals) = ccsencode_naz($a,$eps);        # missing ~= 0
 ($ptr,$rowids,$vals) = ccsencode_g  ($a);             # missing == BAD
 ($ptr,$rowids,$vals) = ccsencode_i  ($i,$ivals,$N);   # generic flat
 ($ptr,$rowids,$vals) = ccsencode_i2d($xi,$yi,$ivals); # generic 2d
 ##---------------------------------------------------------------------
 ## CCS Decoding
 $cols = ccsdecodecols($ptr,$rowids,$nzvals, $xvals
 $a2   = ccsdecode  ($ptr,$rowids,$vals);              # missing == 0
 $a2   = ccsdecode_g($ptr,$rowids,$vals);              # missing == BAD
 ##---------------------------------------------------------------------
 ## CCS Index Conversion
 $nzi  = ccsitonzi  ($ptr,$rowids, $ix,     $missing); # ix =&gt; nzi
 $nzi  = ccsi2dtonzi($ptr,$rowids, $xi,$yi, $missing); # 2d =&gt; nzi
 $ix       = ccswhich  ($ptr,$rowids,$vals);           # CCS =&gt; ix
 ($xi,$yi) = ccswhichND($ptr,$rowids,$vals);           # CCS =&gt; 2d
 $xyi      = ccswhichND($ptr,$rowids,$vals);           # ...as scalar
 ##---------------------------------------------------------------------
 ## CCS Lookup
 $ixvals = ccsget  ($ptr,$rowids,$vals, $ix,$missing);     # ix =&gt; values
 $ixvals = ccsget2d($ptr,$rowids,$vals, $xi,$yi,$missing); # 2d =&gt; values
 ##---------------------------------------------------------------------
 ## CCS Operations
 ($ptrT,$rowidsT,$valsT) = ccstranspose($ptr,$rowids,$vals); # CCS&lt;-&gt;CRS
 ##---------------------------------------------------------------------
 ## Vector Operations, by column
 $nzvals_out = ccsadd_cv ($ptr,$rowids,$nzvals, $colvec);
 $nzvals_out = ccsdiff_cv($ptr,$rowids,$nzvals, $colvec);
 $nzvals_out = ccsmult_cv($ptr,$rowids,$nzvals, $colvec);
 $nzvals_out = ccsdiv_cv ($ptr,$rowids,$nzvals, $colvec);
 ##---------------------------------------------------------------------
 ## Vector Operations, by row
 $nzvals_out = ccsadd_rv ($ptr,$rowids,$nzvals, $rowvec);
 $nzvals_out = ccsdiff_rv($ptr,$rowids,$nzvals, $rowvec);
 $nzvals_out = ccsmult_rv($ptr,$rowids,$nzvals, $rowvec);
 $nzvals_out = ccsdiv_rv ($ptr,$rowids,$nzvals, $rowvec);
 ##---------------------------------------------------------------------
 ## Scalar Operations
 $nzvals_out = $nzvals * 42;  # ... or whatever
 ##---------------------------------------------------------------------
 ## Accumulators
 $rowsumover  = ccssumover ($ptr,$rowids,$nzvals); ##-- like $a-&gt;sumover()
 $colsumovert = ccssumovert($ptr,$rowids,$nzvals); ##-- like $a-&gt;xchg(0,1)-&gt;sumover</code></pre><h2>Encoding</h2> <h3>ccs_encode_compat</h3>
<pre>  Signature: (indx awhich(2,Nnz); avals(Nnz);
              indx $N; indx $M;
              indx [o]ptr(N); indx [o]rowids(Nnz); [o]nzvals(Nnz))
</pre>
<p>Generic wrapper for backwards-compatible <b>ccsencode()</b> variants.</p> <h3>ccsencode</h3> <h3>ccsencode_nz</h3>
<pre>  Signature: (a(N,M); indx [o]ptr(N); indx [o]rowids(Nnz); [o]nzvals(Nnz))
</pre>
<p>Encodes matrix $a() in compressed column format, interpreting zeroes as &quot;missing&quot; values.</p>
<p>Allocates output vectors if required.</p> <h3>ccsencodea</h3> <h3>ccsencode_naz</h3>
<pre>  Signature: (a(N,M); eps(); indx [o]ptr(N); indx [o]rowids(Nnz); [o]nzvals(Nnz))
</pre>
<p>Encodes matrix $a() in CCS format interpreting approximate zeroes as &quot;missing&quot; values. This function is just like <b>ccsencode_nz()</b>, but uses the tolerance parameter $<b>eps()</b> to determine which elements are to be treated as zeroes.</p>
<p>Allocates output vectors if required.</p> <h3>ccsencodeg</h3> <h3>ccsencode_g</h3>
<pre>  Signature: (a(N,M); indx [o]ptr(N); indx [o]rowids(Nnz); [o]nzvals(Nnz))
</pre>
<p>Encodes matrix $a() in CCS format interpreting BAD values as &quot;missing&quot;. Requires bad-value support built into PDL.</p>
<p>Allocates output vectors if required.</p> <h3>ccsencode_i</h3>
<pre>  Signature: (indx ix(Nnz); nzvals(Nnz); indx $N; int [o]ptr(N); indx [o]rowids(Nnz); [o]nzvals_enc(Nnz))
</pre>
<p>General-purpose CCS encoding method for flat indices. Encodes values $<b>nzvals()</b> from flat-index locations $<b>ix()</b> into a CCS matrix ($<b>ptr()</b>, $<b>rowids()</b>, $<b>nzvals_enc()</b>).</p>
<p>Allocates output vectors if required.</p>
<p>$N (~ $a-&gt;<b>dim</b>(0)) must be specified.</p> <h3>ccsencode_i2d</h3>
<pre>  Signature: (
              indx    xvals(Nnz)     ;
              indx    yvals(Nnz)     ;
                      nzvals(Nnz)    ;
              indx    $N             ; ##-- optional
              indx [o]ptr(N)         ;
              indx [o]rowids(Nnz)    ;
                   [o]nzvals_enc(Nnz);
             )
</pre>
<p>General-purpose encoding method. Encodes values $<b>nzvals()</b> from 2d-index locations ($<b>xvals()</b>, $<b>yvals()</b>) in an $N-by-(whatever) PDL into a CCS matrix $<b>ptr()</b>, $<b>rowids()</b>, $<b>nzvals_enc()</b>.</p>
<p>Allocates output vectors if required. If $N is omitted, it defaults to the maximum column index given in $<b>xvals()</b>.</p> <h2>Decoding</h2> <h3>ccsdecodecols</h3>
<pre>  Signature: (
              indx   ptr    (N)  ;
              indx   rowids (Nnz);
                     nzvals (Nnz);
              indx   xvals  (I)  ; # default=sequence($N)
                     missing()   ; # default=0
                     M      ()   ; # default=rowids-&gt;max+1
                  [o]cols   (I,M); # default=new
              )
</pre>
<p>Extract dense columns from a CCS-encoded matrix (no dataflow). Allocates output matrix if required. If $a(N,M) was the dense source matrix for the CCS-encoding, and if missing values are zeros, then the following two calls are equivalent (modulo data flow):</p>

<pre>  $cols = $a-&gt;dice_axis(1,$col_ix);
  $cols = ccsdecodecols($ptr,$rowids,$nzvals, $col_ix,0);
</pre> <h3>ccsdecode</h3>
<pre>  Signature: (indx ptr(N); indx rowids(Nnz); nzvals(Nnz); $M; [o]dense(N,M))
</pre>
<p>Decodes compressed column format vectors $<b>ptr()</b>, $<b>rowids()</b>, and $<b>nzvals()</b> into dense output matrix $a(). Allocates the output matrix if required.</p>
<p>Note that if the original matrix (pre-encoding) contained trailing rows with no nonzero elements, such rows will not be allocated by this method (unless you specify either $M or $dense). In such cases, you might prefer to call <b>ccsdecodecols()</b> directly.</p> <h3>ccsdecode_g</h3>
<pre>  Signature: (indx ptr(N); indx rowids(Nnz); nzvals(Nnz); $M; [o]dense(N,M))
</pre>
<p>Convenience method. Like <b>ccsdecode()</b> but sets &quot;missing&quot; values to BAD.</p> <h2>Index Conversion</h2>
<pre>  Signature: (indx ptr(N); indx rowids(Nnz); indx ind(2,I); indx missing(); indx [o]nzix(I))
</pre> <h3>ccsiNDtonzi</h3>
<p>Convert N-dimensional index values $<b>ind()</b> appropriate for a dense matrix (N,M) into indices $<b>nzix()</b> appropriate for the $<b>rowids()</b> and/or $<b>nzvals()</b> components of the CCS-encoded matrix ($<b>ptr()</b>,$<b>rowids()</b>,$<b>nzvals()</b>). Missing values are returned in $<b>nzix()</b> as $<b>missing()</b>.</p> <h3>ccsi2dtonzi</h3>
<pre>  Signaure: (indx ptr(N); indx rowids(Nnz); indx col_ix(I); indx row_ix(I); indx missing(); indx [o]nzix(I))
</pre>
<p>Convert 2d index values $<b>col_ix()</b> and $<b>row_ix()</b> appropriate for a dense matrix (N,M) into indices $<b>nzix()</b> appropriate for the $<b>rowids()</b> and/or $<b>nzvals()</b> components of the CCS-encoded matrix ($<b>ptr()</b>,$<b>rowids()</b>,$<b>nzvals()</b>). Missing values are returned in $<b>nzix()</b> as $<b>missing()</b>.</p>

<pre>  Signature: (indx ptr(N); indx rowids(Nnz); indx ix(I); indx missing(); indx [o]nzix(I))
</pre> <h3>ccsitonzi</h3>
<p>Convert flat index values $<b>ix()</b> appropriate for a dense matrix (N,M) into indices $<b>nzix()</b> appropriate for the $<b>rowids()</b> and/or $<b>nzvals()</b> components of the CCS-encoded matrix ($<b>ptr()</b>,$<b>rowids()</b>,$<b>nzvals()</b>). Missing values are returned in $<b>nzix()</b> as $<b>missing()</b>.</p> <h3>ccswhichND</h3> <h3>ccswhich2d</h3> <h3>ccswhichfull</h3>
<pre>  Signature: (indx ptr(N); indx rowids(Nnz); nzvals(Nnz); indx [o]which_cols(Nnz); indx [o]which_rows(Nnz)',
</pre>
<p>In scalar context, returns concatenation of $<b>which_cols()</b> and $<b>which_rows()</b>, similar to the builtin <b>whichND()</b>. Note however that <b>ccswhichND()</b> may return its index PDLs sorted in a different order than the builtin <b>whichND()</b> method for dense matrices. Use the <b>qsort()</b> or <b>qsorti()</b> methods if you need sorted index PDLs.</p> <h3>ccswhich</h3>
<pre>  Signature: (indx ptr(N); indx rowids(Nnz); nzvals(Nnz); indx [o]which(Nnz); indx [t]wcols(Nnz)',
</pre>
<p>Convenience method. Calls <b>ccswhichfull()</b>, and scales the output PDLs to correspond to a flat enumeration. The output PDL $<b>which()</b> is <b>not</b> guaranteed to be sorted in any meaningful order. Use the <b>qsort()</b> method if you need sorted output.</p> <h3>ccstranspose</h3>
<pre>  Signature: (indx ptr(N); indx rowids(Nnz); nzvals(Nnz); indx [o]ptrT(M); indx [o]rowidsT(Nnz); [o]nzvalsT(Nnz)',
</pre>
<p>Transpose a compressed matrix.</p> <h2>Lookup</h2> <h3>ccsget2d</h3>
<pre>  Signature: (indx ptr(N); indx rowids(Nnz); nzvals(Nnz); indx xvals(I); indx yvals(I); missing(); [o]ixvals(I))
</pre>
<p>Lookup values in a CCS-encoded PDL by 2d source index (no dataflow). Pretty much like <b>ccsi2dtonzi()</b>, but returns values instead of indices. If you know that your index PDLs $<b>xvals()</b> and $<b>yvals()</b> do not refer to any missing values in the CCS-encoded matrix, then the following two calls are equivalent (modulo dataflow):</p>

<pre>  $ixvals =                ccsget2d   ($ptr,$rowids,$nzvals, $xvals,$yvals,0);
  $ixvals = index($nzvals, ccsi2dtonzi($ptr,$rowids,         $xvals,$yvals,0));
</pre>
<p>The difference is that only the second incantation will cause subsequent changes to $ixvals to be propagated back into $nzvals.</p> <h3>ccsget</h3>
<pre>  Signature: (indx ptr(N); indx rowids(Nnz); nzvals(Nnz); indx ix(I); missing(); [o]ixvals(I))
</pre>
<p>Lookup values in a CCS-encoded PDL by flat source index (no dataflow). Pretty much like <b>ccsitonzi()</b>, but returns values instead of indices. If you know that your index PDL $<b>ix()</b> does not refer to any missing values in the CCS-encoded matrix, then the following two calls are equivalent (modulo dataflow):</p>

<pre>  $ixvals =                ccsget   ($ptr,$rowids,$nzvals, $ix,0);
  $ixvals = index($nzvals, ccsitonzi($ptr,$rowids,         $ix,0))
</pre>
<p>The difference is that only the second incantation will cause subsequent changes to $ixvals to be propagated back into $nzvals.</p> <h2>Vector Operations</h2> <h3>ccs${OP}_cv</h3>
<pre>  Signature: (indx ptr(N); indx rowids(Nnz); nzvals_in(Nnz);  colvec(M);  [o]nzvals_out(Nnz))
</pre>
<p>Column-vector operation ${OP} on CCS-encoded PDL.</p>
<p>Should do something like the following (without decoding the CCS matrix):</p>

<pre> ($colvec ${OP} ccsdecode(\$ptr,\$rowids,\$nzvals))-&gt;ccsencode;
</pre>
<p>Missing values in the CCS-encoded PDL are not affected by this operation.</p>
<p>${OP} is one of the following:</p>

<pre> plus       ##-- addition    (alias: 'add')
 minus      ##-- subtraction (alias: 'diff')
 mult       ##-- multiplication (NOT matrix-multiplication)
 divide     ##-- division    (alias: 'div')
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
</pre> <h3>ccs${OP}_rv</h3>
<pre>  Signature: (indx ptr(N); indx rowids(Nnz); nzvals_in(Nnz);  rowvec(N);  [o]nzvals_out(Nnz))
</pre>
<p>Row-vector operation ${OP} on CCS-encoded PDL. Should do something like the following (without decoding the CCS matrix):</p>

<pre> ($column-&gt;slice(&quot;*1,&quot;) ${OP} ccsdecode($ptr,$rowids,$nzvals))-&gt;ccsencode;
</pre>
<p>Missing values in the CCS-encoded PDL are not effected by this operation.</p>
<p>See ccs${OP}<b>_cv()</b> above for supported operations.</p> <h2>EXAMPLES</h2> <h3>Compressed Column Format Example</h3>
<pre> $a = pdl([
           [10, 0, 0, 0,-2,  0],
           [3,  9, 0, 0, 0,  3],
           [0,  7, 8, 7, 0,  0],
           [3,  0, 8, 7, 5,  0],
           [0,  8, 0, 9, 9, 13],
           [0,  4, 0, 0, 2, -1]
          ]);
 ($ptr,$rowids,$nzvals) = ccsencode($a);
 print join(&quot;\n&quot;, &quot;ptr=$ptr&quot;, &quot;rowids=$rowids&quot;, &quot;nzvals=$nzvals&quot;);
</pre>
<p>... prints something like:</p>

<pre> ptr=[0 3 7 9 12 16]
 rowids=[ 0 1 3 1 2 4 5 2 3 2 3 4  0 3 4 5 1  4  5]
 nzvals=[10 3 3 9 7 8 4 8 8 7 7 9 -2 5 9 2 3 13 -1]
</pre> <h3>Sparse Matrix Example</h3>
<pre> ##-- create a random sparse matrix
 $a  = random(100,100);
 $a *= ($a&gt;.9);
 ##-- encode it
 ($ptr,$rowids,$nzvals) = ccsencode($a);
 ##-- what did we save?
 sub pdlsize { return PDL::howbig($_[0]-&gt;type)*$_[0]-&gt;nelem; }
 print &quot;Encoding saves us &quot;,
       ($saved = pdlsize($a) - pdlsize($ptr) - pdlsize($rowids) - pdlsize($nzvals)),
       &quot; bytes (&quot;, (100.0*$saved/pdlsize($a)), &quot;%)\n&quot;;
</pre>
<p>... prints something like:</p>

<pre> Encoding saves us 71416 bytes (89.27%)
</pre> <h3>Decoding Example</h3>
<pre> ##-- random matrix
 $a = random(100,100);
 ##-- make an expensive copy of $a by encoding &amp; decoding
 ($ptr,$rowids,$nzvals) = ccsencode($a);
 $a2 = ccsdecode($ptr,$rowids,$nzvals);
 ##-- ...and make sure it's good
 print all($a==$a2) ? &quot;Decoding is good!\n&quot; : &quot;Nasty icky bug!\n&quot;;
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Perl by Larry Wall.</p>
<p>PDL by Karl Glazebrook, Tuomas J. Lukka, Christian Soeller, and others.</p>
<p>Original inspiration and algorithms from the SVDLIBC C library by Douglas Rohde; which is itself based on SVDPACKC by Michael Berry, Theresa Do, Gavin O'Brien, Vijay Krishna and Sowmini Varadhan.</p> <h2>KNOWN BUGS</h2>
<p>Many.</p> <h2>AUTHOR</h2>
<p>Bryan Jurish &lt;moocow@cpan.org&gt;</p> <h3>Copyright Policy</h3>
<p>Copyright (C) 2005-2024, Bryan Jurish. All rights reserved.</p>
<p>This package is free software, and entirely without warranty. You may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/3-pdl/">PDL</a></b>(3perl), <b>PDL::SVDLIBC</b>(3perl), <b>PDL::CCS::Nd</b>(3perl),</p>
<p>SVDLIBC: http://tedlab.mit.edu/~dr/SVDLIBC/</p>
<p>SVDPACKC: http://www.netlib.org/svdpack/</p>

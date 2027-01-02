---
title: "PDL::VectorValued::Utils(3)"
name: "pdl-vectorvalued-utils"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-vectorvalued-utils/"
description: "PDL::VectorValued::Utils – Low-level utilities for vector-valued PDLs"
---

<p>PDL::VectorValued::Utils – Low-level utilities for vector-valued PDLs</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL;
 use PDL::VectorValued::Utils;
 ##---------------------------------------------------------------------
 ## ... stuff happens</code></pre> <h2>Vector-Based Run-Length Encoding and Decoding</h2> <h3>vv_rlevec</h3>
<pre> Signature: (c(M,N); indx [o]a(N); [o]b(M,N))
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($a, $b) = vv_rlevec($c);
 vv_rlevec($c, $a, $b);    # all arguments given
 ($a, $b) = $c-&gt;vv_rlevec; # method call
 $c-&gt;vv_rlevec($a, $b);
</pre>
<p>Run-length encode a set of vectors.</p>
<p>Higher-order <b>rle()</b>, for use with <b>qsortvec()</b>.</p>
<p>Given set of vectors $c, generate a vector $a with the number of occurrences of each element (where an &quot;element&quot; is a vector of length $M ocurring in $c), and a set of vectors $b containing the unique values. As for <b>rle()</b>, only the elements up to the first instance of 0 in $a should be considered.</p>
<p>Can be used together with <b>clump()</b> to run-length encode &quot;values&quot; of arbitrary dimensions. Can be used together with <b>rotate()</b>, <b>cat()</b>, <b>append()</b>, and <b>qsortvec()</b> to count N-grams over a 1d PDL.</p>
<p>See also: PDL::Slices::rle, PDL::Ufunc::qsortvec, PDL::Primitive::uniqvec</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;vv_rlevec&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>vv_rldvec</h3>
<pre> Signature: (int a(N); b(M,N); [o]c(M,N))
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> $c = vv_rldvec($a, $b);
 vv_rldvec($a, $b, $c);  # all arguments given
 $c = $a-&gt;vv_rldvec($b); # method call
 $a-&gt;vv_rldvec($b, $c);
</pre>
<p>Run-length decode a set of vectors, akin to a higher-order <b>rld()</b>.</p>
<p>Given a vector $a() of the number of occurrences of each row, and a set $c() of row-vectors each of length $M, run-length decode to $c().</p>
<p>Can be used together with <b>clump()</b> to run-length decode &quot;values&quot; of arbitrary dimensions.</p>
<p>See also: PDL::Slices::rld.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;vv_rldvec&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>vv_enumvec</h3>
<pre> Signature: (v(M,N); int [o]k(N))
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> $k = vv_enumvec($v);
 vv_enumvec($v, $k);  # all arguments given
 $k = $v-&gt;vv_enumvec; # method call
 $v-&gt;vv_enumvec($k);
</pre>
<p>Enumerate a list of vectors with locally unique keys.</p>
<p>Given a sorted list of vectors $v, generate a vector $k containing locally unique keys for the elements of $v (where an &quot;element&quot; is a vector of length $M ocurring in $v).</p>
<p>Note that the keys returned in $k are only unique over a run of a single vector in $v, so that each unique vector in $v has at least one 0 (zero) index in $k associated with it. If you need global keys, see <b>enumvecg()</b>.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;vv_enumvec&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>vv_enumvecg</h3>
<pre> Signature: (v(M,N); int [o]k(N))
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> $k = vv_enumvecg($v);
 vv_enumvecg($v, $k);  # all arguments given
 $k = $v-&gt;vv_enumvecg; # method call
 $v-&gt;vv_enumvecg($k);
</pre>
<p>Enumerate a list of vectors with globally unique keys.</p>
<p>Given a sorted list of vectors $v, generate a vector $k containing globally unique keys for the elements of $v (where an &quot;element&quot; is a vector of length $M ocurring in $v). Basically does the same thing as:</p>

<pre> $k = $v-&gt;vsearchvec($v-&gt;uniqvec);
</pre>
<p>... but somewhat more efficiently.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;vv_enumvecg&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>vv_rleseq</h3>
<pre> Signature: (c(N); indx [o]a(N); [o]b(N))
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($a, $b) = vv_rleseq($c);
 vv_rleseq($c, $a, $b);    # all arguments given
 ($a, $b) = $c-&gt;vv_rleseq; # method call
 $c-&gt;vv_rleseq($a, $b);
</pre>
<p>Run-length encode a vector of subsequences.</p>
<p>Given a vector of $c() of concatenated variable-length, variable-offset subsequences, generate a vector $a containing the length of each subsequence and a vector $b containing the subsequence offsets. As for <b>rle()</b>, only the elements up to the first instance of 0 in $a should be considered.</p>
<p>See also PDL::Slices::rle.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;vv_rleseq&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>vv_rldseq</h3>
<pre> Signature: (int a(N); b(N); [o]c(M))
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> $c = vv_rldseq($a, $b);
 vv_rldseq($a, $b, $c);  # all arguments given
 $c = $a-&gt;vv_rldseq($b); # method call
 $a-&gt;vv_rldseq($b, $c);
</pre>
<p>Run-length decode a subsequence vector.</p>
<p>Given a vector $a() of sequence lengths and a vector $b() of corresponding offsets, decode concatenation of subsequences to $c(), as for:</p>

<pre> $c = null;
 $c = $c-&gt;append($b($_)+sequence($a-&gt;type,$a($_))) foreach (0..($N-1));
</pre>
<p>See also: PDL::Slices::rld.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;vv_rldseq&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>vv_vsearchvec</h3>
<pre> Signature: (find(M); which(M,N); int [o]found())
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>
<p>Routine for searching N-dimensional values - akin to <b>vsearch()</b> for vectors.</p>

<pre> $found   = vsearchvec($find, $which);
 $nearest = $which-&gt;dice_axis(1,$found);
</pre>
<p>Returns for each row-vector in $find the index along dimension N of the least row vector of $which greater or equal to it. $which should be sorted in increasing order. If the value of $find is larger than any member of $which, the index to the last element of $which is returned.</p>
<p>See also: <b>PDL::Primitive::vsearch()</b>.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;vv_vsearchvec&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h2>Vector-Valued Sorting and Comparison</h2>
<p>The following functions are provided for lexicographic sorting of vectors, rsp. axis indices. As of PDL::VectorValued v1.0.12, <b>vv_qsortvec()</b> and <b>vv_qsortveci()</b> are just deprecated aliases for the builtin PDL functions of the same names. Older versions of this module used a dedicated implementation as a workaround for a bug in PDL-2.4.3, which has long since been fixed.</p> <h3>vv_cmpvec</h3>
<pre> Signature: (a(N); b(N); int [o]cmp())
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> $cmp = vv_cmpvec($a, $b);
 vv_cmpvec($a, $b, $cmp);  # all arguments given
 $cmp = $a-&gt;vv_cmpvec($b); # method call
 $a-&gt;vv_cmpvec($b, $cmp);
</pre>
<p>Lexicographically compare a pair of vectors.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;vv_cmpvec&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>vv_qsortvec</h3>
<pre>  Signature: (a(n,m); [o]b(n,m))
</pre>
<p>Deprecated alias for <b>PDL::Ufunc::qsortvec()</b>, which see for details.</p> <h3>vv_qsortveci</h3>
<pre>  Signature: (a(n,m); indx [o]ix(m))
</pre>
<p>Deprecated alias for <b>PDL::Ufunc::qsortveci()</b>, which see for details.</p> <h2>Vector-Valued Set Operations</h2>
<p>The following functions are provided for set operations on sorted vector-valued PDLs.</p> <h3>vv_union</h3>
<pre> Signature: (a(M,NA); b(M,NB); [o]c(M,NC); int [o]nc())
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($c, $nc) = vv_union($a, $b);
 vv_union($a, $b, $c, $nc);    # all arguments given
 ($c, $nc) = $a-&gt;vv_union($b); # method call
 $a-&gt;vv_union($b, $c, $nc);
</pre>
<p>Union of two vector-valued PDLs. Input PDLs $a() and $b() <b>MUST</b> be sorted in lexicographic order. On return, $<b>nc()</b> holds the actual number of vector-values in the union.</p>
<p>In scalar context, slices $c() to the actual number of elements in the union and returns the sliced PDL.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;vv_union&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>vv_intersect</h3>
<pre> Signature: (a(M,NA); b(M,NB); [o]c(M,NC); int [o]nc())
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($c, $nc) = vv_intersect($a, $b);
 vv_intersect($a, $b, $c, $nc);    # all arguments given
 ($c, $nc) = $a-&gt;vv_intersect($b); # method call
 $a-&gt;vv_intersect($b, $c, $nc);
</pre>
<p>Intersection of two vector-valued PDLs. Input PDLs $a() and $b() <b>MUST</b> be sorted in lexicographic order. On return, $<b>nc()</b> holds the actual number of vector-values in the intersection.</p>
<p>In scalar context, slices $c() to the actual number of elements in the intersection and returns the sliced PDL.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;vv_intersect&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>vv_setdiff</h3>
<pre> Signature: (a(M,NA); b(M,NB); [o]c(M,NC); int [o]nc())
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($c, $nc) = vv_setdiff($a, $b);
 vv_setdiff($a, $b, $c, $nc);    # all arguments given
 ($c, $nc) = $a-&gt;vv_setdiff($b); # method call
 $a-&gt;vv_setdiff($b, $c, $nc);
</pre>
<p>Set-difference ($a() \ $b()) of two vector-valued PDLs. Input PDLs $a() and $b() <b>MUST</b> be sorted in lexicographic order. On return, $<b>nc()</b> holds the actual number of vector-values in the computed vector set.</p>
<p>In scalar context, slices $c() to the actual number of elements in the output vector set and returns the sliced PDL.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;vv_setdiff&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h2>Sorted Vector Set Operations</h2>
<p>The following functions are provided for set operations on flat sorted PDLs with unique values. They may be more efficient to compute than the corresponding implementations via <b>PDL::Primitive::setops()</b>.</p> <h3>v_union</h3>
<pre> Signature: (a(NA); b(NB); [o]c(NC); int [o]nc())
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($c, $nc) = v_union($a, $b);
 v_union($a, $b, $c, $nc);    # all arguments given
 ($c, $nc) = $a-&gt;v_union($b); # method call
 $a-&gt;v_union($b, $c, $nc);
</pre>
<p>Union of two flat sorted unique-valued PDLs. Input PDLs $a() and $b() <b>MUST</b> be sorted in lexicographic order and contain no duplicates. On return, $<b>nc()</b> holds the actual number of values in the union.</p>
<p>In scalar context, reshapes $c() to the actual number of elements in the union and returns it.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;v_union&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>v_intersect</h3>
<pre> Signature: (a(NA); b(NB); [o]c(NC); int [o]nc())
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($c, $nc) = v_intersect($a, $b);
 v_intersect($a, $b, $c, $nc);    # all arguments given
 ($c, $nc) = $a-&gt;v_intersect($b); # method call
 $a-&gt;v_intersect($b, $c, $nc);
</pre>
<p>Intersection of two flat sorted unique-valued PDLs. Input PDLs $a() and $b() <b>MUST</b> be sorted in lexicographic order and contain no duplicates. On return, $<b>nc()</b> holds the actual number of values in the intersection.</p>
<p>In scalar context, reshapes $c() to the actual number of elements in the intersection and returns it.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;v_intersect&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>v_setdiff</h3>
<pre> Signature: (a(NA); b(NB); [o]c(NC); int [o]nc())
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($c, $nc) = v_setdiff($a, $b);
 v_setdiff($a, $b, $c, $nc);    # all arguments given
 ($c, $nc) = $a-&gt;v_setdiff($b); # method call
 $a-&gt;v_setdiff($b, $c, $nc);
</pre>
<p>Set-difference ($a() \ $b()) of two flat sorted unique-valued PDLs. Input PDLs $a() and $b() <b>MUST</b> be sorted in lexicographic order and contain no duplicate values. On return, $<b>nc()</b> holds the actual number of values in the computed vector set.</p>
<p>In scalar context, reshapes $c() to the actual number of elements in the difference set and returns it.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;v_setdiff&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h2>Miscellaneous Vector-Valued Operations</h2> <h3>vv_vcos</h3>
<pre> Signature: (a(M,N);b(M);float+ [o]vcos(N))
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> $vcos = vv_vcos($a, $b);
 vv_vcos($a, $b, $vcos);  # all arguments given
 $vcos = $a-&gt;vv_vcos($b); # method call
 $a-&gt;vv_vcos($b, $vcos);
</pre>
<p>Computes the vector cosine similarity of a dense vector $b() with respect to each row $a(*,i) of a dense PDL $a(). This is basically the same thing as:</p>

<pre> ($a * $b)-&gt;sumover / ($a-&gt;pow(2)-&gt;sumover-&gt;sqrt * $b-&gt;pow(2)-&gt;sumover-&gt;sqrt)
</pre>
<p>... but should be much faster to compute, and avoids allocating potentially large temporaries for the vector magnitudes. Output values in $<b>vcos()</b> are cosine similarities in the range [-1,1], except for zero-magnitude vectors which will result in NaN values in $<b>vcos()</b>.</p>
<p>You can use PDL broadcasting to batch-compute distances for multiple $b() vectors simultaneously:</p>

<pre>  $bx   = random($M, $NB);   ##-- get $NB random vectors of size $M
  $vcos = vv_vcos($a,$bx);   ##-- $vcos(i,j) ~ sim($a(,i),$b(,j))
</pre>
<p>Broadcasts over its inputs.</p>
<p><b>vv_vcos()</b> will set the bad status flag on the output piddle $<b>vcos()</b> if it is set on either of the input piddles $a() or $b(), but BAD values will otherwise be ignored for computing the cosine similarity.</p> <h2>ACKNOWLEDGEMENTS</h2>
<ul> <li>Perl by Larry Wall</li> <li>PDL by Karl Glazebrook, Tuomas J. Lukka, Christian Soeller, and others.</li> <li>Code for <b>rlevec()</b> and <b>rldvec()</b> derived from the PDL builtin functions <b>rle()</b> and <b>rld()</b> in $PDL_SRC_ROOT/Basic/Slices/slices.pd</li>
</ul> <h2>KNOWN BUGS</h2>
<p>Probably many.</p> <h2>AUTHOR</h2>
<p>Bryan Jurish &lt;moocow@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<ul> <li>Code for <b>qsortvec()</b> copyright (C) Tuomas J. Lukka 1997. Contributions by Christian Soeller (c.soeller@auckland.ac.nz) and Karl Glazebrook (kgb@aaoepp.aao.gov.au). All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation under certain conditions. For details, see the file COPYING in the PDL distribution. If this file is separated from the PDL distribution, the copyright notice should be included in the file.</li> <li>All other parts copyright (c) 2007-2022, Bryan Jurish. All rights reserved. <p>This package is free software, and entirely without warranty. You may redistribute it and/or modify it under the same terms as Perl itself.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/3-pdl/">PDL</a></b>(3perl)</p>

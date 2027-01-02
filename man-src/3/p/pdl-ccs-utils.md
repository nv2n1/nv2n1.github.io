---
title: "PDL::CCS::Utils(3)"
name: "pdl-ccs-utils"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-ccs-utils/"
description: "PDL::CCS::Utils – Low-level utilities for compressed storage sparse PDLs"
---

<p>PDL::CCS::Utils – Low-level utilities for compressed storage sparse PDLs</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL;
 use PDL::CCS::Utils;
 ##---------------------------------------------------------------------
 ## ... stuff happens</code></pre> <h2>Non-missing Value Counts</h2> <h3>nnz</h3>
<pre> Signature: (a(N); indx [o]nnz())
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> $nnz = nnz($a);
 nnz($a, $nnz);  # all arguments given
 $nnz = $a-&gt;nnz; # method call
 $a-&gt;nnz($nnz);
</pre>
<p>Get number of non-zero values in a PDL $a(); For 1d PDLs, should be equivalent to:</p>

<pre> $nnz = nelem(which($a!=0));
</pre>
<p>For k&gt;1 dimensional PDLs, projects via number of nonzero elements to N-1 dimensions by computing the number of nonzero elements along the the 1st dimension.</p>
<p>Broadcasts over its inputs.</p>
<p>The output PDL $<b>nnz()</b> never contains BAD values.</p> <h3>nnza</h3>
<pre> Signature: (a(N); eps(); indx [o]nnz())
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> $nnz = nnza($a, $eps);
 nnza($a, $eps, $nnz);  # all arguments given
 $nnz = $a-&gt;nnza($eps); # method call
 $a-&gt;nnza($eps, $nnz);
</pre>
<p>Like <b>nnz()</b> using tolerance constant $<b>eps()</b>. For 1d PDLs, should be equivalent to:</p>

<pre> $nnz = nelem(which(!$a-&gt;approx(0,$eps)));
</pre>
<p>Broadcasts over its inputs.</p>
<p>The output PDL $<b>nnz()</b> never contains BAD values.</p> <h2>Encoding Utilities</h2> <h3>ccs_encode_pointers</h3>
<pre> Signature: (indx ix(Nnz); indx N(); indx [o]ptr(Nplus1); indx [o]ixix(Nnz))
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($ptr, $ixix) = ccs_encode_pointers($ix, $N);
 ccs_encode_pointers($ix, $N, $ptr, $ixix);    # all arguments given
 ($ptr, $ixix) = $ix-&gt;ccs_encode_pointers($N); # method call
 $ix-&gt;ccs_encode_pointers($N, $ptr, $ixix);
</pre>
<p>General CCS encoding utility.</p>
<p>Get a compressed storage &quot;pointer&quot; vector $ptr for a dimension of size $N with non-missing values at indices $ix. Also returns a vector $<b>ixix()</b> which may be used as an index for $<b>ix()</b> to align its elements with $<b>ptr()</b> along the compressed dimension.</p>
<p>The induced vector $ix-&gt;index($ixix) is guaranteed to be stably sorted along dimension $N():</p>

<pre> \forall $i,$j with 1 &lt;= $i &lt; $j &lt;= $Nnz :
  $ix-&gt;index($ixix)-&gt;at($i) &lt; $ix-&gt;index($ixix)-&gt;at($j)   ##-- primary sort on $ix()
 or
  $ixix-&gt;at($i)             &lt; $ixix-&gt;at($j)               ##-- ... stable
</pre>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_encode_pointers&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h2>Decoding Utilities</h2> <h3>ccs_decode_pointer</h3>
<pre> Signature: (indx ptr(Nplus1); indx proj(Nproj); indx [o]projix(NnzProj); indx [o]nzix(NnzProj); PDL_Indx nnzProj)
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($projix, $nzix) = ccs_decode_pointer($ptr, $proj, $nnzProj);
 ccs_decode_pointer($ptr, $proj, $projix, $nzix, $nnzProj);    # all arguments given
 ($projix, $nzix) = $ptr-&gt;ccs_decode_pointer($proj, $nnzProj); # method call
 $ptr-&gt;ccs_decode_pointer($proj, $projix, $nzix, $nnzProj);
</pre>
<p>General CCS decoding utility.</p>
<p>Project indices $<b>proj()</b> from a compressed storage &quot;pointer&quot; vector $<b>ptr()</b>. If unspecified, $<b>proj()</b> defaults to:</p>

<pre> sequence($ptr-&gt;dim(0) - 1)
</pre>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_decode_pointer&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h2>Indexing Utilities</h2> <h3>ccs_xindex1d</h3>
<pre> Signature: (indx which(Ndims,Nnz); indx a(Na); indx [o]nzia(NnzA); indx [o]nnza(); PDL_Indx sizeNnzA)
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($nzia, $nnza) = ccs_xindex1d($which, $a, $sizeNnzA);
 ccs_xindex1d($which, $a, $nzia, $nnza, $sizeNnzA);    # all arguments given
 ($nzia, $nnza) = $which-&gt;ccs_xindex1d($a, $sizeNnzA); # method call
 $which-&gt;ccs_xindex1d($a, $nzia, $nnza, $sizeNnzA);
</pre>
<p>Compute indices $<b>nzai()</b> along dimension &quot;Nnz&quot; of $<b>which()</b> whose initial values $which(0,$nzai) match some element of $a(). Appropriate for indexing a sparse encoded PDL with non-missing entries at $<b>which()</b> along the 0th dimension, a la dice_axis(0,$a). $which((0),) and $a() must be both sorted in ascending order.</p>
<p>In list context, returns a list ($nzai,$nnza), where $<b>nnza()</b> is the number of indices found, and $nzai are those &quot;Nnz&quot; indices. In scalar context, trims the output vector $<b>nzai()</b> to $<b>nnza()</b> elements.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_xindex1d&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>ccs_xindex2d</h3>
<pre> Signature: (indx which(Ndims,Nnz); indx a(Na); indx b(Nb); indx [o]ab(Nab); indx [o]nab())
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($ab, $nab) = ccs_xindex2d($which, $a, $b);
 ccs_xindex2d($which, $a, $b, $ab, $nab);    # all arguments given
 ($ab, $nab) = $which-&gt;ccs_xindex2d($a, $b); # method call
 $which-&gt;ccs_xindex2d($a, $b, $ab, $nab);
</pre>
<p>Compute indices along dimension &quot;NNz&quot; of $<b>which()</b> corresponding to any combination of values in the Cartesian product of $a() and $b(). Appropriate for indexing a 2d sparse encoded PDL with non-missing entries at $<b>which()</b> via the ND-index piddle $a-&gt;slice(&quot;*1,&quot;)-&gt;cat($b)-&gt;<b>clump</b>(2)-&gt;xchg(0,1), i.e. all pairs $ai,$bi with $ai in $a() and $bi in $b(). $a() and $b() values must be be sorted in ascending order</p>
<p>In list context, returns a list ($ab,$nab), where $<b>nab()</b> is the number of indices found, and $ab are those &quot;Nnz&quot; indices. In scalar context, trims the output vector $<b>ab()</b> to $<b>nab()</b> elements.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_xindex2d&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h2>Debugging Utilities</h2> <h3>ccs_dump_which</h3>
<pre> Signature: (indx which(Ndims,Nnz); SV *HANDLE; char *fmt; char *fsep; char *rsep)
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ccs_dump_which($which, $HANDLE, $fmt, $fsep, $rsep); # all arguments given
 $which-&gt;ccs_dump_which($HANDLE, $fmt, $fsep, $rsep); # method call
</pre>
<p>Print a text dump of an index PDL to the filehandle &quot;HANDLE&quot;, which default to &quot;STDUT&quot;. $fmt is a <b>printf()</b> format to use for output, which defaults to &quot;%td&quot;. $fsep and $rsep are field-and record separators, which default to a single space and $/, respectively.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_dump_which&quot; does not process bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Perl by Larry Wall.</p>
<p>PDL by Karl Glazebrook, Tuomas J. Lukka, Christian Soeller, and others.</p> <h2>KNOWN BUGS</h2>
<p>Probably many.</p> <h2>AUTHOR</h2>
<p>Bryan Jurish &lt;moocow@cpan.org&gt;</p> <h3>Copyright Policy</h3>
<p>Copyright (C) 2007-2024, Bryan Jurish. All rights reserved.</p>
<p>This package is free software, and entirely without warranty. You may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/3-pdl/">PDL</a></b>(3perl)</p>

---
title: "PDL::VectorValued(3)"
name: "pdl-vectorvalued"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-vectorvalued/"
description: "PDL::VectorValued – Utilities for vector-valued PDLs"
---

<p>PDL::VectorValued – Utilities for vector-valued PDLs</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL;
 use PDL::VectorValued;
 ##---------------------------------------------------------------------
 ## ... stuff happens</code></pre><h2>DESCRIPTION</h2>
<p>PDL::VectorValued provides generalizations of some elementary PDL functions to higher-order PDLs which treat vectors as &quot;data values&quot;.</p> <h2>ALIASES</h2>
<p>To facilitate incorporation of selected vector-valued functions into the PDL core, the PDL:PP-, XS-, C-, and perl-level functions defined by this module in the &quot;PDL::VectorValued::Utils&quot; package namespace all carry a &quot;vv_&quot; prefix as of PDL::VectorValued v1.0.19 Prior to v1.0.19, many of these functions (e.g. cmpvec()) were defined by this module without a &quot;vv_&quot; prefix.</p>
<p>For PDL::VectorValued &gt;= v1.0.19 and PDL &gt; v2.079, most vector-valued functions are expected to be defined in the PDL core. For such &quot;moving&quot; functions &quot;FUNC&quot;, the PDL core implementations will be imported into the &quot;PDL::VectorValued&quot; namespace as both &quot;FUNC&quot; and &quot;vv_FUNC&quot;, clobbering any local implementation from the &quot;PDL::VectorValued::Utils&quot; namespace. Local implementations &quot;vv_FUNC&quot; which were previously defined and exported as &quot;FUNC&quot; or for which no binding for *PDL::FUNC exists will be bound to both *PDL::VectorValued::FUNC and *PDL::FUNC, and exported by default, for backwards-compatibility.</p>
<p>Functions expected to move to the PDL core are:</p>
<ul> <li>New code should use FUNC() or PDL::FUNC().</li> <li>Backwards-compatible code can use FUNC() or PDL::VectorValued::FUNC().</li> <li>Direct use of PDL::VectorValued::Utils::vv_FUNC() is deprecated.</li> <li>Direct use of PDL::VectorValued::Utils::FUNC() is likely broken as of PDL::VectorValued v1.0.19.</li>
</ul> <h2>FUNCTIONS</h2> <h3>vv_uniqvec</h3>
<pre>  Signature: (v(N,M); [o]vu(N,MU))
</pre>
<p>Drop-in replacement for broken <b>uniqvec()</b> which uses <b>vv_qsortvec()</b>. Otherwise copied from PDL::Primitive::primitive.pd.</p>
<p>See also: PDL::VectorValued::Utils::vv_qsortvec, PDL::Primitive::uniqvec.</p> <h2>Higher-Order Run-Length Encoding and Decoding</h2>
<p>The following functions generalize the builtin PDL functions <b>rle()</b> and <b>rld()</b> for higher-order &quot;values&quot;.</p>
<p>See also: <b>PDL::VectorValued::Utils::vv_rlevec()</b>, <b>PDL::VectorValued::Utils::vv_rldvec()</b>.</p> <h3>vv_rleND</h3>
<pre>  Signature: (data(@vdims,N); int [o]counts(N); [o]elts(@vdims,N))
</pre>
<p>Run-length encode a set of (sorted) n-dimensional values.</p>
<p>Generalization of <b>rle()</b> and <b>vv_rlevec()</b>: given set of values $data, generate a vector $counts with the number of occurrences of each element (where an &quot;element&quot; is a matrix of dimensions @vdims ocurring as a sequential run over the final dimension in $data), and a set of vectors $elts containing the elements which begin a run. Really just a wrapper for <b>clump()</b> and <b>rlevec()</b>.</p>
<p>See also: PDL::Slices::rle, PDL::Ngrams::VectorValued::Utils::vv_rlevec.</p> <h3>vv_rldND</h3>
<pre>  Signature: (int counts(N); elts(@vdims,N); [o]data(@vdims,N);)
</pre>
<p>Run-length decode a set of (sorted) n-dimensional values.</p>
<p>Generalization of <b>rld()</b> and <b>rldvec()</b>: given a vector $<b>counts()</b> of the number of occurrences of each @vdims-dimensioned element, and a set $<b>elts()</b> of @vdims-dimensioned elements, run-length decode to $<b>data()</b>.</p>
<p>Really just a wrapper for <b>clump()</b> and <b>rldvec()</b>.</p>
<p>See also: PDL::Slices::rld, PDL::VectorValued::Utils::rldvec</p> <h2>Datatype Utilities</h2> <h3>vv_indx</h3>
<pre>  Signature: vv_indx()
</pre>
<p>Returns PDL::Type subclass used for indices. If built with PDL &lt; v2.007, this should return &quot;PDL::long&quot;, otherwise &quot;PDL::indx&quot;.</p> <h3>Low-Level Functions</h3>
<p>Some additional low-level functions are provided in the PDL::VectorValued::Utils package. See PDL::VectorValued::Utils for details.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>perl by Larry Wall.</p> <h2>AUTHOR</h2>
<p>Bryan Jurish &lt;moocow@cpan.org&gt;</p>
<p>PDL by Karl Glazebrook, Tuomas J. Lukka, Christian Soeller, and others.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2022, Bryan Jurish. All rights reserved.</p>
<p>This package is free software. You may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/3-pdl/">PDL</a></b>(3perl), <b>PDL::VectorValued::Utils</b>(3perl)</p>

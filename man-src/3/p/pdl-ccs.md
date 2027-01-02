---
title: "PDL::CCS(3)"
name: "pdl-ccs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-ccs/"
description: "PDL::CCS – Sparse N-dimensional PDLs with compressed column storage"
---

<p>PDL::CCS – Sparse N-dimensional PDLs with compressed column storage</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL;
 use PDL::CCS;
 ## ... stuff happens ...</code></pre><h2>DESCRIPTION</h2>
<p>PDL::CCS is now just a wrapper package which pulls in a number of submodules. See the documentation of the respective modules for details.</p> <h3>Modules</h3>
<dl> 
<dt>PDL::CCS::Nd</dt> 
<dd>Perl class for representing large sparse N-dimensional numeric structures using sorted index vector-vectors and a flat vector of non-missing values. Supports a subset of the perl-side PDL API.</dd> 
<dt>PDL::CCS::Compat</dt> 
<dd>Backwards-compatibility module for Harwell-Boeing compressed row- or column-storage.</dd> 
<dt>PDL::CCS::Functions</dt> 
<dd>Some useful generic pure-perl functions for dealing directly with CCS-, CRS-, and index-encoded PDLs.</dd> 
<dt>PDL::CCS::Utils</dt> 
<dd>Low-level generic PDL::PP utilities for Harwell-Boeing encoding and decoding &quot;pointers&quot; along arbitrary dimensions of a sparse PDL given an index list.</dd> 
<dt>PDL::CCS::Ops</dt> 
<dd>Low-level generic PDL::PP utilities for blockwise alignment of pairs of sparse index-encoded PDLs, useful for implementing binary operations.</dd> 
<dt>PDL::CCS::Ufunc</dt> 
<dd>Various low-level ufunc (accumulator) utilities for index-encoded PDLs.</dd> 
<dt>PDL::CCS::MatrixOps</dt> 
<dd>Low-level generic PDL::PP utilities for matrix operations on index-encoded PDLs.</dd> 
<dt>PDL::CCS::IO::FastRaw</dt> 
<dd>PDL::IO::FastRaw wrappers for PDL::CCS::Nd objects.</dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Perl by Larry Wall.</p>
<p>PDL by Karl Glazebrook, Tuomas J. Lukka, Christian Soeller, and others.</p>
<p>Original inspiration and algorithms from the SVDLIBC C library by Douglas Rohde; which is itself based on SVDPACKC by Michael Berry, Theresa Do, Gavin O'Brien, Vijay Krishna and Sowmini Varadhan.</p> <h2>KNOWN BUGS</h2>
<ul> <li>PDL::CCS::Nd supports only a subset of the PDL API (i.e. is not really a PDL).</li> <li>Binary operations via alignment only work correctly when missing values are annihilators.</li> <li>Misleading module name: PDL::CCS::Nd objects actually use a native COO (full coordinate list) format rather than CRS (compressed row storage) or CCS (compressed column storage); see &lt;https://en.wikipedia.org/wiki/Sparse_matrix#Coordinate_list_(COO)&gt; for a discussion.</li>
</ul> <h2>AUTHOR</h2>
<p>Bryan Jurish &lt;moocow@cpan.org&gt;</p> <h3>Copyright Policy</h3>
<p>Copyright (C) 2005-2024 by Bryan Jurish. All rights reserved.</p>
<p>This package is free software, and entirely without warranty. You may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/3-pdl/">PDL</a></b>(3perl), <b>PDL::CCS::Nd</b>(3perl), <b>PDL::SVDLIBC</b>(3perl), &lt;https://en.wikipedia.org/wiki/Sparse_matrix&gt;.</p>

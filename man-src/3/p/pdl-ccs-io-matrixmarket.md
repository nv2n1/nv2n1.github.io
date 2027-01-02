---
title: "PDL::CCS::IO::MatrixMarket(3)"
name: "pdl-ccs-io-matrixmarket"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-ccs-io-matrixmarket/"
description: "PDL::CCS::IO::MatrixMarket – Matrix Market Exchange Format text I/O for PDL::CCS::Nd"
---

<p>PDL::CCS::IO::MatrixMarket – Matrix Market Exchange Format text I/O for PDL::CCS::Nd</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL;
 use PDL::CCS::Nd;
 use PDL::CCS::IO::MatrixMarket;
 $ccs = PDL::CCS::Nd-&gt;newFromWhich($which,$nzvals);
 ccs_writemm($ccs,"ccs.mm");     # write a sparse matrix market text file
 $ccs2 = ccs_readmm("ccs.mm");   # read a sparse matrix market text file
 $dense = random(10,10);         # ... also supported for dense piddles
 writemm($dense, "file.mm");     # write a dense matrix market text file
 $dense2 = readmm("file.mm");    # read a dense matrix market text file</code></pre><h2>I/O Utilities</h2> <h3>ccs_writemm</h3>
<p>Write a PDL::CCS::Nd object as a MatrixMarket sparse coordinate text file.</p>

<pre> ccs_writemm($ccs,$filename_or_fh)
 ccs_writemm($ccs,$filename_or_fh,\%opts)
</pre>
<p>Options %opts:</p>

<pre> start  =&gt; $i,      ##-- index of first element (like perl $[); default=1 for MatrixMarket compatibility
 header =&gt; $bool,   ##-- write embedded PDL::CCS::Nd header? (default=do)
</pre> <h3>writemm</h3>
<p>Write a dense PDL as a MatrixMarket array text file.</p>

<pre> writemm($pdl,$filename_or_handle)
 writemm($pdl,$filename_or_handle,\%opts)
</pre>
<p>Options %opts: (none yet)</p> <h3>ccs_readmm</h3>
<p>Read a Matrix Market sparse coordinate text file as a PDL::CCS::Nd object using <b>PDL::IO::Misc::rcols()</b>.</p>

<pre> $ccs = ccs_readmm($filename_or_fh)
 $ccs = ccs_readmm($filename_or_fh,\%opts)
</pre>
<p>Options %opts:</p>

<pre> start  =&gt; $i,      ##-- index of first element (like perl $[); default=1 for MatrixMarket compatibility
 header =&gt; $bool,   ##-- attempt to read embedded CCS header from file (default=do)
 sorted =&gt; $bool,   ##-- assume input data is sorted (default=0)
 nomagic =&gt; $bool,  ##-- don't check for matrix market magic header (default:do)
</pre> <h3>readmm</h3>
<p>Read a Matrix Market dense array text file as a dense pdl using <b>PDL::IO::Misc::rcols()</b>.</p>

<pre> $pdl = readmm($fname)
 $pdl = readmm($fname,\%opts)
</pre>
<p>Options %opts:</p>

<pre> nomagic =&gt; $bool,  ##-- don't check for matrix market magic header (default:do)
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Perl by Larry Wall.</p>
<p>PDL by Karl Glazebrook, Tuomas J. Lukka, Christian Soeller, and others.</p> <h2>AUTHOR</h2>
<p>Bryan Jurish &lt;moocow@cpan.org&gt;</p> <h3>Copyright Policy</h3>
<p>Copyright (C) 2015-2024, Bryan Jurish. All rights reserved.</p>
<p>This package is free software, and entirely without warranty. You may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>perl, PDL, PDL::CCS::Nd, PDL::CCS::IO::FastRaw, PDL::CCS::IO::FITS, PDL::CCS::IO::LDAC, the matrix market format documentation at &lt;http://math.nist.gov/MatrixMarket/formats.html&gt; ...</p>

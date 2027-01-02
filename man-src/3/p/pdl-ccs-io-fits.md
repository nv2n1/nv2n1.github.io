---
title: "PDL::CCS::IO::FITS(3)"
name: "pdl-ccs-io-fits"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-ccs-io-fits/"
description: "PDL::CCS::IO::FITS – PDL::IO::FITS wrappers for PDL::CCS::Nd"
---

<p>PDL::CCS::IO::FITS – PDL::IO::FITS wrappers for PDL::CCS::Nd</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL;
 use PDL::CCS::Nd;
 use PDL::CCS::IO::FITS;
 $ccs = PDL::CCS::Nd-&gt;newFromWhich($which,$nzvals);
 ccs_wfits($ccs,$fname);         # write a pair of FITS files
 $ccs2 = ccs_readfits($fname);   # read a pair of FITS files</code></pre><h2>I/O Utilities</h2> <h3>ccs_wfits</h3>
<p>Write a pair of FITS files using <b>PDL::IO::FITS::wfits()</b>. Piddles of type indx will be implicitly converted to long, since they are not currently supported by PDL::IO::FITS in PDL v2.014.</p>

<pre> ccs_wfits($ccs,$fname)
 ccs_wfits($ccs,$fname,\%opts)
</pre>
<p>Options %opts:</p>

<pre> Header      =&gt; $Header,       ##-- default=&quot;$fname.hdr&quot;
 ixFile      =&gt; $ixFile,       ##-- default=&quot;$fname.ix.fits&quot;
 nzFile      =&gt; $nzFile,       ##-- default=&quot;$fname.nz.fits&quot;
</pre> <h3>ccs_rfits</h3>
<p>Read a pair of FITS files using <b>PDL::IO::FITS::rfits()</b>.</p>

<pre> $ccs = ccs_rfits($fname)
 $ccs = ccs_rfits($fname,\%opts)
</pre>
<p>Options %opts:</p>

<pre> Header   =&gt; $Header,      ##-- default=&quot;$fname.hdr&quot;
 ixFile   =&gt; $ixFile,      ##-- default=&quot;$fname.ix.fits&quot;
 nzFile   =&gt; $nzFile,      ##-- default=&quot;$fname.nz.fits&quot;
 sorted   =&gt; $bool,        ##-- is data on disk already sorted? (default=1)
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Perl by Larry Wall.</p>
<p>PDL by Karl Glazebrook, Tuomas J. Lukka, Christian Soeller, and others.</p> <h2>AUTHOR</h2>
<p>Bryan Jurish &lt;moocow@cpan.org&gt;</p> <h3>Copyright Policy</h3>
<p>Copyright (C) 2015-2024, Bryan Jurish. All rights reserved.</p>
<p>This package is free software, and entirely without warranty. You may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>perl, PDL, PDL::CCS::Nd, PDL::CCS::IO::FastRaw, PDL::CCS::IO::MatrixMarket, PDL::CCS::IO::LDAC, ...</p>

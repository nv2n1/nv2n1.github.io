---
title: "PDL::CCS::IO::FastRaw(3)"
name: "pdl-ccs-io-fastraw"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-ccs-io-fastraw/"
description: "PDL::CCS::IO::FastRaw – PDL::IO::FastRaw wrappers for PDL::CCS::Nd"
---

<p>PDL::CCS::IO::FastRaw – PDL::IO::FastRaw wrappers for PDL::CCS::Nd</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL;
 use PDL::CCS::Nd;
 use PDL::CCS::IO::FastRaw;
 $ccs = PDL::CCS::Nd-&gt;newFromWhich($which,$nzvals);
 ccs_writefraw($ccs,$fname);     # write a pair of raw files
 $ccs2 = ccs_readfraw($fname);   # read a pair of raw files
 $ccs3 = ccs_mapfraw($fname,{ReadOnly=&gt;1}); # mmap a pair of files, don't read yet</code></pre><h2>I/O Utilities</h2> <h3>ccs_writefraw</h3>
<p>Write a pair of raw binary files using <b>PDL::IO::FastRaw::writefraw()</b>.</p>

<pre> ccs_writefraw($ccs,$fname)
 ccs_writefraw($ccs,$fname,\%opts)
</pre>
<p>Options %opts:</p>

<pre> Header      =&gt; $Header,       ##-- default=&quot;$fname.hdr&quot;
 ixFile      =&gt; $ixFile,       ##-- default=&quot;$fname.ix&quot;
 ixHeader    =&gt; $ixHeader,     ##-- default=&quot;$ixFile.hdr&quot;
 nzFile      =&gt; $nzFile,       ##-- default=&quot;$fname.nz&quot;
 nzHeader    =&gt; $nzHeader,     ##-- default=&quot;$nzFile.hdr&quot;
</pre> <h3>ccs_readfraw</h3>
<p>Read a pair of raw binary files using <b>PDL::IO::FastRaw::readfraw()</b>.</p>

<pre> $ccs = ccs_readfraw($fname)
 $ccs = ccs_readfraw($fname,\%opts)
</pre>
<p>Options %opts:</p>

<pre> Header   =&gt; $Header,      ##-- default=&quot;$fname.hdr&quot;
 ixFile   =&gt; $ixFile,      ##-- default=&quot;$fname.ix&quot;
 ixHeader =&gt; $ixHeader,    ##-- default=&quot;$ixFile.hdr&quot;
 nzFile   =&gt; $nzFile,      ##-- default=&quot;$fname.nz&quot;
 nzHeader =&gt; $nzHeader,    ##-- default=&quot;$nzFile.hdr&quot;
 sorted   =&gt; $bool,        ##-- is data on disk already sorted? (default=1)
</pre> <h3>ccs_mapfraw</h3>
<p>Read a pair of raw binary files using <b>PDL::IO::FastRaw::readfraw()</b>.</p>

<pre> $ccs = ccs_mapfraw($fname)
 $ccs = ccs_mapfraw($fname,\%opts)
</pre>
<p>Global options in %opts:</p>

<pre> Header    =&gt; $Header,   ##-- default=&quot;$fname.hdr&quot;
 ReadOnly  =&gt; $bool,     ##-- read-only mode?
 Dims      =&gt; \@dims,    ##-- logical dimensions (~ \@pdims)
 Datatype  =&gt; $type,     ##-- CCS::Nd datatype
 Creat     =&gt; $bool,     ##-- create file(s)?
 Trunc     =&gt; $bool,     ##-- truncate file(s)?
</pre>
<p>CCS::Nd options in %opts:</p>

<pre> flags     =&gt; $flags,    ##-- CCS::Nd flags
 nnz       =&gt; $nnz,      ##-- CCS::Nd nnz
 pdims     =&gt; \@pdims,   ##-- CCS::Nd physical dimensions
 vdims     =&gt; \@vdims,   ##-- CCS::Nd virtual dimensions
 sorted    =&gt; $bool,     ##-- is data on disk sorted? (default=1)
</pre>
<p>Component options in %opts, for ${c} in qw(ix nz):</p>

<pre> &quot;${c}${opt}&quot; =&gt; $cValue,   ##-- override global option ${opt}
 &quot;${c}File&quot;   =&gt; $cFile,    ##-- default=&quot;$fname.${c}&quot;
 &quot;${c}Header&quot; =&gt; $cHeader,  ##-- default=&quot;$cFile.hdr&quot;
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Perl by Larry Wall.</p>
<p>PDL by Karl Glazebrook, Tuomas J. Lukka, Christian Soeller, and others.</p> <h2>AUTHOR</h2>
<p>Bryan Jurish &lt;moocow@cpan.org&gt;</p> <h3>Copyright Policy</h3>
<p>Copyright (C) 2015-2024, Bryan Jurish. All rights reserved.</p>
<p>This package is free software, and entirely without warranty. You may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>perl, PDL, PDL::CCS::Nd, PDL::CCS::IO::FITS, PDL::CCS::IO::MatrixMarket, PDL::CCS::IO::LDAC, ...</p>

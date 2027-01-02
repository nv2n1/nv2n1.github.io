---
title: "PDL::CCS::IO::LDAC(3)"
name: "pdl-ccs-io-ldac"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-ccs-io-ldac/"
description: "PDL::CCS::IO::LDAC – LDA-C format text I/O for PDL::CCS::Nd"
---

<p>PDL::CCS::IO::LDAC – LDA-C format text I/O for PDL::CCS::Nd</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL;
 use PDL::CCS::Nd;
 use PDL::CCS::IO::LDAC;
 ##-- (Document x Term) matrix
 $dtm = PDL::CCS::Nd-&gt;newFromWhich($which,$nzvals);
 
 ccs_writeldac($dtm,"dtm.ldac");   # write a sparse LDA-C text file
 $dtm2 = ccs_readldac("dtm.ldac"); # read a sparse LDA-C text file
 ###-- (Term x Document) matrix in document-primary format
 $tdm = $dtm-&gt;xchg(0,1)-&gt;make_physically_indexed();
 
 ccs_writeldac($tdm,"tdm.ldac",   {transpose=&gt;1});
 $dtm2 = ccs_readldac("tdm.ldac", {transpose=&gt;1});</code></pre><h2>I/O Utilities</h2> <h3>ccs_writeldac</h3>
<p>Write a 2d PDL::CCS::Nd (Document x Term) matrix as an LDA-C text file. If the &quot;transpose&quot; option is specified and true, the input matrix $ccs is treated as as a (Term x Document) matrix, and output lines correspond to logical dimension 1 of $ccs. Otherwise, output lines correspond to logical dimension 0 of $ccs, which is expected to be a (Document x Term) matrix.</p>

<pre> ccs_writeldac($ccs,$filename_or_fh)
 ccs_writeldac($ccs,$filename_or_fh,\%opts)
</pre>
<p>Options %opts:</p>

<pre> header =&gt; $bool,     ##-- do/don't write a header to the output file (default=do)
 transpose =&gt; $bool,  ##-- treat input $ccs as (Term x Document) matrix (default=don't)
</pre> <h3>ccs_readldac</h3>
<p>Read a 2d (Document x Term) matrix from an LDA-C text file as a PDL::CCS::Nd object. If the &quot;transpose&quot; option is specified and true, the output matrix $ccs will be a (Term x Document) matrix, and input lines correspond to logical dimension 1 of $ccs. Otherwise, input lines correspond to logical dimension 0 of $ccs, which will be returned as a (Document x Term) matrix.</p>

<pre> $ccs = ccs_readldac($filename_or_fh)
 $ccs = ccs_readldac($filename_or_fh,\%opts)
</pre>
<p>Options %opts:</p>

<pre> header =&gt; $bool,    ##-- do/don't try to read header data from the output file (default=do)
 type =&gt; $type,      ##-- value datatype (default: from header or $PDL::IO::Misc::deftype)
 transpose =&gt; $bool, ##-- generate a (Term x Document) matrix (default=don't)
 sorted =&gt; $bool,    ##-- assume input is lexicographically sorted (only if not transposed; default=don't)
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Perl by Larry Wall.</p>
<p>PDL by Karl Glazebrook, Tuomas J. Lukka, Christian Soeller, and others.</p>
<p>LDA-C package by by David M. Blei.</p> <h2>AUTHOR</h2>
<p>Bryan Jurish &lt;moocow@cpan.org&gt;</p> <h3>Copyright Policy</h3>
<p>Copyright (C) 2015-2024, Bryan Jurish. All rights reserved.</p>
<p>This package is free software, and entirely without warranty. You may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>perl, PDL, PDL::CCS::Nd, PDL::CCS::IO::FastRaw, PDL::CCS::IO::FITS, PDL::CCS::IO::MatrixMarket, the LDA-C package documentation at &lt;http://www.cs.princeton.edu/~blei/lda-c/&gt; ...</p>

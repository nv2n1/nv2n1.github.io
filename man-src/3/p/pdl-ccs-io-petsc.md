---
title: "PDL::CCS::IO::PETSc(3)"
name: "pdl-ccs-io-petsc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-ccs-io-petsc/"
description: "PDL::CCS::IO::PETSc – PETSc-compatible I/O for PDL::CCS::Nd"
---

<p>PDL::CCS::IO::PETSc – PETSc-compatible I/O for PDL::CCS::Nd</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL;
 use PDL::CCS::Nd;
 use PDL::CCS::IO::PETSc;
 ##-- sparse 2d matrix
 $ccs = PDL::CCS::Nd-&gt;newFromWhich($which,$nzvals);
 
 ccs_wpetsc($ccs,"ccs.petsc");      # write a sparse binary PETSc file
 $ccs2 = ccs_rpetsc("ccs.petsc");   # read a sparse binary PETSc file</code></pre><h2>I/O Utilities</h2> <h3>ccs_wpetsc</h3>
<p>Write a 2d PDL::CCS::Nd matrix in PETSc sparse binary format.</p>

<pre> ccs_wpetsc($ccs,$filename_or_fh)
 ccs_wpetsc($ccs,$filename_or_fh,\%opts)
</pre>
<p>Options %opts:</p>

<pre> class_id  =&gt; $int,   ##-- PETSc MAT_FILE_CLASSID (default=1211216; see petsc/include/petscmat.h)
 pack_int  =&gt; $pack,  ##-- pack template for PETSc integers (default='N')
 pack_val  =&gt; $pack,  ##-- pack template for PETSc values (default='d&gt;')
 ioblock   =&gt; $size,  ##-- I/O block size (default=8192)
</pre> <h3>ccs_rpetsc</h3>
<p>REad a 2d PDL::CCS::Nd matrix from PETSc sparse binary format.</p>

<pre> $ccs = ccs_rpetsc($filename_or_fh)
 $ccs = ccs_rpetsc($filename_or_fh,\%opts)
</pre>
<p>Options %opts:</p>

<pre> pack_int  =&gt; $pack,  ##-- pack template for PETSc integers (default='N')
 pack_val  =&gt; $pack,  ##-- pack template for PETSc values (default='d&gt;')
 ioblock   =&gt; $size,  ##-- I/O block size (default=8192)
 type      =&gt; $type,  ##-- value type to return (default: double)
 sorted    =&gt; $bool,  ##-- assume input is lexicographically sorted (only if not transposted; default=do)
 flags     =&gt; $flags, ##-- flags for new ccs object (default=$PDL::CCS::Nd::CCSND_FLAGS_DEFAULT)
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Perl by Larry Wall.</p>
<p>PDL by Karl Glazebrook, Tuomas J. Lukka, Christian Soeller, and others.</p> <h2>AUTHOR</h2>
<p>Bryan Jurish &lt;moocow@cpan.org&gt;</p> <h3>Copyright Policy</h3>
<p>Copyright (C) 2015-2024, Bryan Jurish. All rights reserved.</p>
<p>This package is free software, and entirely without warranty. You may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>perl, PDL, PDL::CCS::Nd, PDL::CCS::IO::FastRaw, PDL::CCS::IO::FITS, PDL::CCS::IO::MatrixMarket, PDL::CCS::IO::LDAC, the PETSc binary matrix format definition at &lt;http://www.mcs.anl.gov/petsc/petsc-current/docs/manualpages/Mat/MatLoad.html&gt;, the PETSc homepage at &lt;http://www.mcs.anl.gov/petsc/&gt;. ...</p>

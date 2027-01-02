---
title: "Bio::DB::Sam::Constants(3)"
name: "bio-db-sam-constants"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-sam-constants/"
description: "Bio::DB::Sam::Constants – Constants for use with SAM/BAM"
---

<p>Bio::DB::Sam::Constants -- Constants for use with SAM/BAM</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::DB::Sam::Constants;
 my $pad_flag = BAM_CPAD;</code></pre><h2>DESCRIPTION</h2>
<p>This module exports several constants for use with the SAM/BAM module. See the SAM documentation for their interpretation.</p>
<dl> 
<dt>Cigar operations</dt> 
<dd> <pre>  BAM_CIGAR_SHIFT
  BAM_CIGAR_MASK
  BAM_CMATCH
  BAM_CINS
  BAM_CDEL
  BAM_CREF_SKIP
  BAM_CSOFT_CLIP
  BAM_CHARD_CLIP
  BAM_CPAD
    </pre> </dd> 
<dt>FLAGS</dt> 
<dd>A hashref that maps flag values to human-readable names. For example:  <pre> FLAGS-&gt;{0x0008} == 'M_UNMAPPED'
    </pre> </dd> 
<dt>RFLAGS</dt> 
<dd>The reverse of FLAGS:  <pre> FLAGS-&gt;{M_UNMAPPED} == 0x0008
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Bio::Perl, Bio::DB::Sam, Bio::DB::Bam::Alignment</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@oicr.on.ca&gt;. &lt;lincoln.stein@bmail.com&gt;</p>
<p>Copyright (c) 2009-2015 Ontario Institute for Cancer Research.</p>
<p>This package and its accompanying libraries are free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0, the Apache 2.0 License, or the GNU General Public License (version 1 or higher). Refer to LICENSE for the full license text.</p>

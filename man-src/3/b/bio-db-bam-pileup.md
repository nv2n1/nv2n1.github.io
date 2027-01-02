---
title: "Bio::DB::Bam::Pileup(3)"
name: "bio-db-bam-pileup"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-bam-pileup/"
description: "Bio::DB::Bam::Pileup – Object passed to pileup() callback"
---

<p>Bio::DB::Bam::Pileup -- Object passed to pileup() callback</p> <h2>SYNOPSIS</h2>
<pre><code>See "The generic fetch() and pileup() methods" in Bio::DB::Sam for how this object is passed to pileup callbacks.</code></pre><h2>DESCRIPTION</h2>
<p>A Bio::DB::Bam::Pileup object (or a Bio::DB::Bam::PileupWrapper object) is passed to the callback passed to the Bio::DB::Sam-&gt;<b>pileup()</b> method for each column in a sequence alignment. The only difference between the two is that the latter returns the more convenient Bio::DB::Bam::AlignWrapper objects in response to the <b>alignment()</b> method, at the cost of some performance loss.</p> <h3>Methods</h3>
<dl> 
<dt>$alignment = $pileup-&gt;alignment</dt> 
<dd>Return the Bio::DB::Bam::Alignment or Bio::DB::Bam::AlignWrapper object representing the aligned read.</dd> 
<dt>$alignment = $pileup-&gt;b</dt> 
<dd>This method is an alias for <b>alignment()</b>. It is available for compatibility with the C API.</dd> 
<dt>$qpos = $pileup-&gt;qpos</dt> 
<dd>Return the position of this aligned column in read coordinates, using zero-based coordinates.</dd> 
<dt>$pos = $pileup-&gt;pos</dt> 
<dd>Return the position of this aligned column in read coordinates, using 1-based coordinates.</dd> 
<dt>$indel = $pileup-&gt;indel</dt> 
<dd>If this column is an indel, return a positive integer for an insertion relative to the reference, a negative integer for a deletion relative to the reference, or 0 for no indel at this column.</dd> 
<dt>$is_del = $pileup-&gt;is_del</dt> 
<dd>True if the base on the padded read is a deletion.</dd> 
<dt>$level = $pileup-&gt;level</dt> 
<dd>If <b>pileup()</b> or <b>fast_pileup()</b> was invoked with the &quot;keep_level&quot; flag, then this method will return a positive integer indicating the level of the read in a printed multiple alignment.</dd> 
<dt>$pileup-&gt;is_head</dt> 
 
<dt>$pileup-&gt;is_tail</dt> 
<dd>These fields are defined in bam.h but their interpretation is obscure.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Bio::Perl, Bio::DB::Sam, Bio::DB::Bam::Alignment, Bio::DB::Bam::Constants</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@oicr.on.ca&gt;. &lt;lincoln.stein@bmail.com&gt;</p>
<p>Copyright (c) 2009-2015 Ontario Institute for Cancer Research.</p>
<p>This package and its accompanying libraries are free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0, the Apache 2.0 License, or the GNU General Public License (version 1 or higher). Refer to LICENSE for the full license text.</p>

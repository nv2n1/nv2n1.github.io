---
title: "Bio::DB::Bam::Query(3)"
name: "bio-db-bam-query"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-bam-query/"
description: "Bio::DB::Bam::Query – Object representing the query portion of a BAM/SAM alignment"
---

<p>Bio::DB::Bam::Query -- Object representing the query portion of a BAM/SAM alignment</p> <h2>SYNOPSIS</h2>
<p>Given an alignment retrieved from a Bio::DB::Sam database,</p><pre><code> my $query = $alignment-&gt;query;
 my $name   = $query-&gt;display_name;
 my $start  = $query-&gt;start;
 my $end    = $query-&gt;end;
 my $dna    = $query-&gt;dna;    # dna string
 my $seq    = $query-&gt;seq;    # Bio::PrimarySeq object
 my @scores = $query-&gt;qscore; # quality score</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple Bio::SeqFeatureI object that represents the query part of a SAM alignment.</p> <h3>Methods</h3>
<dl> 
<dt>$seqid = $query-&gt;seq_id</dt> 
<dd>The name of the read.</dd> 
<dt>$name = $query-&gt;name</dt> 
<dd>The read name (same as seq_id in this case).</dd> 
<dt>$name = $query-&gt;display_name</dt> 
<dd>The read display_name (same as seq_id in this case).</dd> 
<dt>$tag = $query-&gt;primary_tag</dt> 
<dd>The string &quot;match&quot;.</dd> 
<dt>$tag = $query-&gt;source_tag</dt> 
<dd>The string &quot;sam/bam&quot;.</dd> 
<dt>$start = $query-&gt;start</dt> 
<dd>The start of the match in read coordinates.</dd> 
<dt>$end = $query-&gt;end</dt> 
<dd>The end of the match in read coordinates;</dd> 
<dt>$len = $query-&gt;length</dt> 
<dd>The length of the read.</dd> 
<dt>$seq = $query-&gt;seq</dt> 
<dd>A Bio::PrimarySeq representing the read sequence in REFERENCE orientation.</dd> 
<dt>$scores = $query-&gt;qscore</dt> 
<dd>The read quality scores. In a list context, a list of integers equal in length to the read sequence length. In a scalar context, an array ref. The qscores are in REFERENCE sequence orientation.</dd> 
<dt>$dna = $query-&gt;dna</dt> 
<dd>The DNA string in reference sequence orientation.</dd> 
<dt>$strand = $query-&gt;strand</dt> 
<dd>If the query was reversed to align it, -1. Otherwise +1.</dd> 
<dt>$seq = $query-&gt;subseq($start,$end)</dt> 
<dd>Return a Bio::PrimarySeq object representing the requested subsequence on the read.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Bio::Perl, Bio::DB::Sam, Bio::DB::Bam::Alignment, Bio::DB::Bam::Constants</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@oicr.on.ca&gt;. &lt;lincoln.stein@bmail.com&gt;</p>
<p>Copyright (c) 2009-2015 Ontario Institute for Cancer Research.</p>
<p>This package and its accompanying libraries are free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0, the Apache 2.0 License, or the GNU General Public License (version 1 or higher). Refer to LICENSE for the full license text.</p>

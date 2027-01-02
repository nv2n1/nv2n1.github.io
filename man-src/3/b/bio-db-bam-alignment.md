---
title: "Bio::DB::Bam::Alignment(3)"
name: "bio-db-bam-alignment"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-bam-alignment/"
description: "Bio::DB::Bam::Alignment – The SAM/BAM alignment object"
---

<p>Bio::DB::Bam::Alignment -- The SAM/BAM alignment object</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::DB::Sam;
 my $sam = Bio::DB::Sam-&gt;new(-fasta=&gt;"data/ex1.fa",
                             -bam  =&gt;"data/ex1.bam");
 my @alignments = $sam-&gt;get_features_by_location(-seq_id =&gt; 'seq2',
                                                 -start  =&gt; 500,
                                                 -end    =&gt; 800);
 for my $a (@alignments) {
    my $seqid  = $a-&gt;seq_id;
    my $start  = $a-&gt;start;
    my $end    = $a-&gt;end;
    my $strand = $a-&gt;strand;
    my $ref_dna= $a-&gt;dna;
    my $query_start  = $a-&gt;query-&gt;start;
    my $query_end    = $a-&gt;query-&gt;end;
    my $query_strand = $a-&gt;query-&gt;strand;
    my $query_dna    = $a-&gt;query-&gt;dna;
   
    my $cigar     = $a-&gt;cigar_str;
    my @scores    = $a-&gt;qscore;     # per-base quality scores
    my $score     = $a-&gt;qstring;    # TAM-style quality string
    my $match_qual= $a-&gt;qual;       # quality of the match
    my $paired = $a-&gt;get_tag_values('PAIRED');
 }</code></pre><h2>DESCRIPTION</h2>
<p>The Bio::DB::Bam::Alignment and Bio::DB::Bam::AlignWrapper classes together represent an alignment between a sequence read (the &quot;query&quot;) and a reference sequence (the &quot;target&quot;). Bio::DB::Bam::Alignment adheres strictly to the C-level BAM library's definition of a bam1_t* and is used in the Bio::DB::Sam low-level API The latter adds convenience methods that make it similar to a BioPerl Bio::SeqFeatureI object. This manual page describes both.</p> <h2>High-level Bio::DB::Bam::Alignment methods</h2>
<p>These methods are provided by Bio::DB::Bam::Alignment, and are intended to be compatible with the Bio::SeqFeatureI interfaces. Note that these objects are <b>not</b> compatible with Bio::Align::AlignI, as the BAM API is fundamentally incompatible with the BioPerl API for alignments (the first deals with the alignment of a single read against the reference sequence, while the second deals with a multiple alignment).</p>
<p>Note that the high-level API return Bio::DB::Bam::AlignWrapper objects <b>except</b> in the case of the callback to the <b>fast_pileup()</b> method. In this case only, the object returned by calling $pileup-&gt;b() is a Bio::DB::Bam::Alignment object for performance reasons.</p>
<dl> 
<dt>$seq_id = $align-&gt;seq_id</dt> 
<dd>Return the seq_id of the reference (target) sequence. This method is only available in the Bio::DB::Bam::AlignWrapper extension.</dd> 
<dt>$start = $align-&gt;start</dt> 
<dd>Return the start of the alignment in 1-based reference sequence coordinates.</dd> 
<dt>$end = $align-&gt;end</dt> 
<dd>Return the end of the alignment in 1-based reference sequence coordinates.</dd> 
<dt>$len = $align-&gt;length</dt> 
<dd>Return the length of the alignment on the reference sequence.</dd> 
<dt>$mseqid = $align-&gt;mate_seq_id</dt> 
<dd>Return the seq_id of the mate's reference (target) sequence. This method is only available in the Bio::DB::AlignWrapper extension.</dd> 
<dt>$mstart = $align-&gt;mate_start</dt> 
<dd>For paired reads, return the start of the mate's alignment in 1-based reference sequence coordinates.</dd> 
<dt>$mend = $align-&gt;mate_end</dt> 
<dd>For paired reads, return the end position of the mate's alignment in 1-based reference sequence coordinates.</dd> 
<dt>$mlen = $align-&gt;mate_len</dt> 
<dd>For mate-pairs, retrieve the length of the mate's alignment on the reference sequence.</dd> 
<dt>$strand = $align-&gt;strand</dt> 
<dd>Return the strand of the alignment as -1 for reversed, +1 for forward. <p>NOTE: In versions 1.00-1.06, this method always returned +1. As of version 1.07, this behavior is fixed.</p> </dd> 
<dt>$mstrand = $align-&gt;mstrand</dt> 
<dd>If the read has a mate pair, return the strand of the mate in the format -1 or +1.</dd> 
<dt>$ref_dna = $align-&gt;dna</dt> 
<dd>Returns the <b>reference</b> sequence's DNA across the aligned region. If an MD tag is present in the alignment, it will be used preferentially to reconstruct the reference sequence. Otherwise the reference DNA access object passed to Bio::DB::Sam-&gt;<b>new()</b> will be used.</dd> 
<dt>$ref_dna = $align-&gt;seq</dt> 
<dd>The <b>reference</b> sequence's DNA as a Bio::PrimarySeqI object (useful for passing to BioPerl functions and for calculating subsequences and reverse complements).</dd> 
<dt>$query = $align-&gt;query</dt> 
<dd>This method returns a Bio::DB::Alignment::Query object that can be used to retrieve information about the query sequence. The next few entries show how to use this object.</dd> 
<dt>$read_name = $align-&gt;query-&gt;name</dt> 
<dd>The name of the read.</dd> 
<dt>$q_start = $align-&gt;query-&gt;start</dt> 
<dd>This returns the start position of the query (read) sequence in 1-based coordinates. It acts via a transient Bio::DB::Bam::Query object that is provided for Bio::Graphics compatibility (see Bio::Graphics).</dd> 
<dt>$q_end = $align-&gt;query-&gt;end</dt> 
<dd>This returns the end position of the query sequence in 1-based coordinates.</dd> 
<dt>$q_len = $align-&gt;query-&gt;length</dt> 
<dd>Return the length of the alignment on the read.</dd> 
<dt>$scores = $align-&gt;query-&gt;score</dt> 
<dd>Return an array reference containing the unpacked quality scores for each base of the query sequence. The length of this array reference will be equal to the length of the read.</dd> 
<dt>$read_dna = $align-&gt;query-&gt;dna</dt> 
<dd>The read's DNA string.</dd> 
<dt>$read_seq = $align-&gt;query-&gt;seq</dt> 
<dd>The read's DNA as a Bio::PrimarySeqI object.</dd> 
<dt>$target = $align-&gt;target;</dt> 
<dd>The <b>target()</b> method is similar to <b>query()</b>, except that it follows Bio::AlignIO conventions for how to represent minus strand alignments. The object returned has <b>start()</b>, <b>end()</b>, <b>qscore()</b>, <b>dna()</b> and <b>seq()</b> methods, but for minus strand alignments the sequence will be represented as it appears on the reverse strand, rather than on the forward strand. This has the advantage of giving you the read as it came off the machine, before being reverse complemented for use in the SAM file.</dd> 
<dt>$query = $align-&gt;hit</dt> 
<dd>The <b>hit()</b> method is identical to <b>target()</b> and returns information about the read. It is present for compatibility with some of the Bio::Graphics glyphs, which use <b>hit()</b> to represent the non-reference sequence in aligned sequences.</dd> 
<dt>$primary_id = $align-&gt;primary_id</dt> 
<dd>This method synthesizes a unique ID for the alignment which can be passed to $sam-&gt;<b>get_feature_by_id()</b> to retrieve the alignment at a later date.</dd> 
<dt>@tags = $align-&gt;get_all_tags</dt> 
<dd>Return all tag names known to this alignment. This includes SAM flags such as M_UNMAPPED, as well as auxiliary flags such as H0. The behavior of this method depends on the value of -expand_flags when the SAM object was created. If false (the default), then the standard SAM flags will be concatenated together into a single string and stored in a tag named 'FLAGS'. The format of this tag value is the list of one or more flag constants separated by the &quot;|&quot; character, as in: &quot;PAIRED|MAP_PAIR|REVERSED|SECOND_MATE&quot;. If -expand_flags was true, then each flag becomes its own named tag, such as &quot;MAP_PAIR&quot;.</dd> 
<dt>@values = $align-&gt;get_tag_values($tag)</dt> 
<dd>Given a tag name, such as 'PAIRED' or 'H0', return its value(s). -expand_flags must be true in order to use the standard SAM flag constants as tags. Otherwise, they can be fetched by asking for the &quot;FLAGS&quot; tag, or by using the low-level methods described below.</dd> 
<dt>$is_true = $align-&gt;has_tag($tag)</dt> 
<dd>Return true if the alignment has the indicated tag.</dd> 
<dt>$string = $align-&gt;cigar_str</dt> 
<dd>Return the CIGAR string for this alignment in conventional human readable format (e.g. &quot;M34D1M1&quot;).</dd> 
<dt>$arrayref = $align-&gt;cigar_array</dt> 
<dd>Return a reference to an array representing the CIGAR string. This is an array of arrays, in which each subarray consists of a CIGAR operation and a count. Example:  <pre> [ ['M',34], ['D',1], ['M1',1] ]
    </pre> </dd> 
<dt>($ref,$matches,$query) = $align-&gt;padded_alignment</dt> 
<dd>Return three strings that show the alignment between the reference sequence (the target) and the query. It will look like this:  <pre> $ref     AGTGCCTTTGTTCA-----ACCCCCTTGCAACAACC
 $matches ||||||||||||||     |||||||||||||||||
 $query   AGTGCCTTTGTTCACATAGACCCCCTTGCAACAACC
    </pre> </dd> 
<dt>$str = $align-&gt;aux</dt> 
<dd>Returns the text version of the SAM tags, e.g. &quot;XT:A:M NM:i:2 SM:i:37 AM:i:37 XM:i:1 XO:i:1 XG:i:1 MD:Z:6^C0A47&quot;</dd> 
<dt>$str = $align-&gt;tam_line</dt> 
<dd>Returns the TAM (text) representation of the alignment (available in the high-level &quot;AlignWrapper&quot; interface only).</dd> 
<dt>$tag = $align-&gt;primary_tag</dt> 
<dd>This is provided for Bio::SeqFeatureI compatibility. Return the string &quot;match&quot;.</dd> 
<dt>$tag = $align-&gt;source_tag</dt> 
<dd>This is provided for Bio::SeqFeatureI compatibility. Return the string &quot;sam/bam&quot;.</dd> 
<dt>@parts = $align-&gt;get_SeqFeatures</dt> 
<dd>Return subfeatures of this alignment. If you have fetched a &quot;read_pair&quot; feature, this will be the two mate pair objects (both of type Bio::DB::Bam::AlignWrapper). If you have -split_splices set to true in the Bio::DB::Sam database, calling <b>get_SeqFeatures()</b> will return the components of split alignments. See &quot;Bio::DB::Sam Constructor and basic accessors&quot; in Bio::DB::Sam for an example of how to use this.</dd>
</dl> <h2>Low-level Bio::DB::Bam::Alignment methods</h2>
<p>These methods are available to objects of type Bio::DB::Bam::Alignment as well as Bio::DB::Bam::AlignWrapper and closely mirror the native C API.</p>
<dl> 
<dt>$align = Bio::DB::Bam::Alignment-&gt;new</dt> 
<dd>Create a new, empty alignment object. This is usually only needed when iterating through a TAM file using Bio::DB::Tam-&gt;<b>read1()</b>.</dd> 
<dt>$tid = $align-&gt;tid( [$new_tid] )</dt> 
<dd>Return the target ID of the alignment. Optionally you may change the tid by providing it as an argument (currently this is the only field that you can change; the functionality was implemented as a proof of principle).</dd> 
<dt>$read_name = $align-&gt;qname</dt> 
<dd>Returns the name of the read.</dd> 
<dt>$pos = $align-&gt;pos</dt> 
<dd>0-based leftmost coordinate of the aligned sequence on the reference sequence.</dd> 
<dt>$end = $align-&gt;calend</dt> 
<dd>The 0-based rightmost coordinate of the aligned sequence on the reference sequence after taking alignment gaps into account.</dd> 
<dt>$len = $align-&gt;cigar2qlen</dt> 
<dd>The length of the query sequence calculated from the CIGAR string.</dd> 
<dt>$quality = $align-&gt;qual</dt> 
<dd>The quality score for the alignment as a whole.</dd> 
<dt>$flag = $align-&gt;flag</dt> 
<dd>The bitwise flag field (see the SAM documentation).</dd> 
<dt>$mtid = $align-&gt;mtid</dt> 
<dd>For paired reads, the target ID of the mate's alignment.</dd> 
<dt>$mpos = $align-&gt;mpos</dt> 
<dd>For paired reads, the 0-based leftmost coordinate of the mate's alignment on the reference sequence.</dd> 
<dt>$n_cigar = $align-&gt;n_cigar</dt> 
<dd>Number of CIGAR operations in this alignment.</dd> 
<dt>$length = $align-&gt;l_qseq</dt> 
<dd>The length of the query sequence (the read).</dd> 
<dt>$dna = $align-&gt;qseq</dt> 
<dd>The actual DNA sequence of the query. As in the SAM file, reads that are aligned to the minus strand of the reference are returned in reverse complemented form.</dd> 
<dt>$score_str = $align-&gt;_qscore</dt> 
<dd>A packed binary string containing the quality scores for each base of the read. It will be the same length as the DNA. You may unpack it using unpack('C*',$score_str), or use the high-level <b>qscore()</b> method.</dd> 
<dt>$score_arry = $align-&gt;qscore</dt> 
 
<dt>@score_arry = $align-&gt;qscore</dt> 
<dd>In a scalar context return an array reference containing the unpacked quality scores for each base of the query sequence. In a list context return a list of the scores. This array is in the same orientation as the reference sequence.</dd> 
<dt>$score_str = $align-&gt;qstring</dt> 
<dd>Returns the quality string in the same format used in the SAM (TAM) file.</dd> 
<dt>$length = $align-&gt;isize</dt> 
<dd>The calculated insert size for mapped paired reads.</dd> 
<dt>$length = $align-&gt;l_aux</dt> 
<dd>The length of the align &quot;auxiliary&quot; data.</dd> 
<dt>$value = $align-&gt;aux_get(&quot;tag&quot;)</dt> 
<dd>Given an auxiliary tag, such as &quot;H0&quot;, return its value.</dd> 
<dt>@keys = $align-&gt;aux_keys</dt> 
<dd>Return the list of auxiliary tags known to this alignment.</dd> 
<dt>$data = $align-&gt;data</dt> 
<dd>Return a packed string containing the alignment data (sequence, quality scores and cigar string).</dd> 
<dt>$length = $align-&gt;data_len</dt> 
<dd>Return the current length of the alignment data.</dd> 
<dt>$length = $align-&gt;m_data</dt> 
<dd>Return the maximum length of the alignment data.</dd> 
<dt>$is_paired = $align-&gt;paired</dt> 
<dd>Return true if the aligned read is part of a mate/read pair (regardless of whether the mate mapped).</dd> 
<dt>$is_proper = $align-&gt;proper_pair</dt> 
<dd>Return true if the aligned read is part of a mate/read pair and both partners mapped to the reference sequence.</dd> 
<dt>$is_unmapped = $align-&gt;unmapped</dt> 
<dd>Return true if the read failed to align.</dd> 
<dt>$mate_is_unmapped = $align-&gt;munmapped</dt> 
<dd>Return true if the read's mate failed to align.</dd> 
<dt>$reversed = $align-&gt;reversed</dt> 
<dd>Return true if the aligned read was reverse complemented prior to aligning.</dd> 
<dt>$mate_reversed = $align-&gt;mreversed</dt> 
<dd>Return true if the aligned read's mate was reverse complemented prior to aligning.</dd> 
<dt>$isize = $align-&gt;isize</dt> 
<dd>For mate-pairs, return the computed insert size.</dd> 
<dt>$arrayref = $align-&gt;cigar</dt> 
<dd>This returns the CIGAR data in its native BAM format. You will receive an arrayref in which each operation and count are packed together into an 8-bit structure. To decode each element you must use the following operations:  <pre> use Bio::DB::Sam::Constants;
 my $c   = $align-&gt;cigar;
 my $op  = $c-&gt;[0] &amp; BAM_CIGAR_MASK;
 my $len = $c-&gt;[0] &gt;&gt; BAM_CIGAR_SHIFT;
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Bio::Perl, Bio::DB::Sam, Bio::DB::Bam::Constants</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@oicr.on.ca&gt;. &lt;lincoln.stein@bmail.com&gt;</p>
<p>Copyright (c) 2009-2015 Ontario Institute for Cancer Research.</p>
<p>This package and its accompanying libraries are free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0, the Apache 2.0 License, or the GNU General Public License (version 1 or higher). Refer to LICENSE for the full license text.</p>

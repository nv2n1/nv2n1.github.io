---
title: "Bio::DB::HTS::Query(3)"
name: "bio-db-hts-query"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-hts-query/"
description: "Bio::DB::HTS::Query – Object representing the query portion of a BAM/SAM alignment"
---

<h2>LICENSE</h2>
<p>Copyright [2015-2018] EMBL-European Bioinformatics Institute</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>

<pre>     http://www.apache.org/licenses/LICENSE-2.0
</pre>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p> <h2>AUTHOR</h2>
<p>Rishi Nag &lt;rishi@ebi.ac.uk&lt;gt&gt;</p> <h2>NAME</h2>
<p>Bio::DB::HTS::Query -- Object representing the query portion of a BAM/SAM alignment</p> <h2>SYNOPSIS</h2>
<p>Given an alignment retrieved from a Bio::DB::HTS database,</p><pre><code> my $query = $alignment-&gt;query;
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
<p>Bio::Perl, Bio::DB::HTS, Bio::DB::HTS::Alignment, Bio::DB::HTS::Constants</p>

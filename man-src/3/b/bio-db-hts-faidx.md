---
title: "Bio::DB::HTS::Faidx(3)"
name: "bio-db-hts-faidx"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-hts-faidx/"
description: "Faidx – Perl extension for accessing bgzip compressed and indexed FASTA using htslib"
---

<h2>LICENSE</h2>
<p>Copyright [2015-2018] EMBL-European Bioinformatics Institute</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>

<pre>     http://www.apache.org/licenses/LICENSE-2.0
</pre>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p> <h2>NAME</h2>
<p>Faidx -- Perl extension for accessing bgzip compressed and indexed FASTA using htslib</p> <h2>SYNOPSIS</h2>
<pre><code> #include the module
 use Bio::DB::HTS::Faidx;
 #create the index object
 my $fasta = "$Bin/data/Saccharomyces_cerevisiae.R64-1-1.dna.chromosome.I.fa.gz" ;
 my $location = "I:1-100" ;
 my $seq_id = "I" ;
 my $index = Bio::DB::HTS::Faidx-&gt;new($fasta);
 #get sequence using the location
 my $seq = "" ;
 my $length = 0 ;
 ($seq, $length) = $index-&gt;get_sequence($location);
 $seq = $index-&gt;get_sequence_no_length($location);
 $length = $index-&gt;length($seq_id);
 #get sequence using the separate parameters.
 #Note here that the sequence start and end points are zero indexed, so code accordingly.
 ($seq, $length) = $index-&gt;get_sequence2("I",1,99);
 $seq = $index-&gt;get_sequence2_no_length("I",1,99);
 my @seq_ids = $index-&gt;get_all_sequence_ids();
 #returns 1 if sequence ID is present, 0 if not
 my $has_seq = $index-&gt;has_sequence('I');</code></pre><h2>AUTHOR</h2>
<p>Rishi Nag</p>

---
title: "Bio::DB::HTS::Kseq::Record(3)"
name: "bio-db-hts-kseq-record"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-hts-kseq-record/"
description: "Bio::DB::HTS::Kseq::Record – Entry from a Kseq iterator"
---

<h2>LICENSE</h2>
<p>Copyright [2015-2018] EMBL-European Bioinformatics Institute</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>

<pre>     http://www.apache.org/licenses/LICENSE-2.0
</pre>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p> <h2>NAME</h2>
<p>Bio::DB::HTS::Kseq::Record -- Entry from a Kseq iterator</p> <h2>SYNOPSIS</h2>
<pre><code>  while(my $r = $iter-&gt;next_seq()) {
    say $r-&gt;name;
    say $r-&gt;desc;
    say $r-&gt;seq;
    say $r-&gt;qual;
  }</code></pre><h3>METHODS</h3><dl> 
<dt>&quot;name&quot;</dt> 
<dd>The name of a FASTA/Q record</dd> 
<dt>&quot;desc&quot;</dt> 
<dd>The description from a FASTA/Q record</dd> 
<dt>&quot;seq&quot;</dt> 
<dd>The sequence from a FASTA/Q record</dd> 
<dt>&quot;qual&quot;</dt> 
<dd>The quality string from a FASTA/Q record</dd>
</dl>

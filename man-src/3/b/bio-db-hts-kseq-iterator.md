---
title: "Bio::DB::HTS::Kseq::Iterator(3)"
name: "bio-db-hts-kseq-iterator"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-hts-kseq-iterator/"
description: "Bio::DB::HTS::Kseq::Iterator – The Kseq iterator"
---

<h2>LICENSE</h2>
<p>Copyright [2015-2018] EMBL-European Bioinformatics Institute</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>

<pre>     http://www.apache.org/licenses/LICENSE-2.0
</pre>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p> <h2>NAME</h2>
<p>Bio::DB::HTS::Kseq::Iterator - The Kseq iterator</p> <h2>DESCRIPTION</h2>
<p>An object for iterating through the available records. Other methods are available but are undocumented because you should be using the &quot;next_seq&quot; methods as much as possible.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $iter = $kseq-&gt;iterator();
  while(my $r = $iter-&gt;next_seq()) {
    say $r-&gt;name;
    say $r-&gt;desc;
    say $r-&gt;seq;
    say $r-&gt;qual;
  }</code></pre><h3>METHODS</h3><dl> 
<dt>&quot;next_seq&quot;</dt> 
<dd>Returns a blessed &quot;Bio::DB::HTS::Kseq::Record&quot; instance.</dd> 
<dt>&quot;next_seq_hash&quot;</dt> 
<dd>Returns a raw HashRef with the keys name, desc, seq and qual available.</dd>
</dl>

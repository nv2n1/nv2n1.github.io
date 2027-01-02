---
title: "Bio::DB::HTS::Kseq(3)"
name: "bio-db-hts-kseq"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-hts-kseq/"
description: "Bio::DB::HTS::Kseq – Bindings to Kseq"
---

<h2>LICENSE</h2>
<p>Copyright [2015-2018] EMBL-European Bioinformatics Institute</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>

<pre>     http://www.apache.org/licenses/LICENSE-2.0
</pre>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p> <h2>NAME</h2>
<p>Bio::DB::HTS::Kseq - Bindings to Kseq</p> <h2>DESCRIPTION</h2>
<p>Bindings to the Kseq library for iterating through a locally held FASTA/FASTQ file very quickly. Supports compressed and uncompressed files alongside filehandles.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $kseq = Bio::DB::HTS::Kseq-&gt;new('path/to/file');
  my $iter = $kseq-&gt;iterator();
  while(my $r = $iter-&gt;next_seq()) {
    say $r-&gt;name;
    say $r-&gt;desc;
    say $r-&gt;seq;
    say $r-&gt;qual;
  }
  # Allowing the object to go out of scope will close down all file handles</code></pre><h3>METHODS</h3><dl> 
<dt>&quot;new&quot;</dt> 
<dd> <pre>  my $kseq = Bio::DB::HTS::Kseq-&gt;new('path/to/file');
    </pre> <p>Returns an instance of this object from a file path.</p> </dd> 
<dt>&quot;newfh&quot;</dt> 
<dd> <pre>  open my $fh, '&lt;', 'path' or die &quot;Cannot open path: $!&quot;;
  binmode $fh;
  my $kseq = Bio::DB::HTS::Kseq-&gt;newfh($fh);
    </pre> <p>Returns an instance of this object from an opened file handle. This supports any known Perl glob/filehandle type</p> </dd> 
<dt>&quot;iterator&quot;</dt> 
<dd> <pre>  my $iter = $kseq-&gt;iterator();
    </pre> <p>Returns the kseq iterator object</p> </dd>
</dl>

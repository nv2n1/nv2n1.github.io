---
title: "Bio::DB::HTS::Tabix::Iterator(3)"
name: "bio-db-hts-tabix-iterator"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-hts-tabix-iterator/"
description: "Bio::DB::HTS::Tabix::Iterator – XS module wrapping around a tabix hts_itr_t"
---

<h2>LICENSE</h2>
<p>Copyright [2015-2018] EMBL-European Bioinformatics Institute</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>

<pre>     http://www.apache.org/licenses/LICENSE-2.0
</pre>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p> <h2>NAME</h2>
<p>Bio::DB::HTS::Tabix::Iterator - XS module wrapping around a tabix hts_itr_t</p> <h2>SYNOPSIS</h2>
<p>You shouldn't be instantiating one of these manually it needs a load of pointers. Usage would be through Bio::DB::HTS::Tabix:</p><pre><code>    use feature qw( say );
    use Bio::DB::HTS::Tabix;
    my $tabix = Bio::DB::HTS::Tabix-&gt;new( filename =&gt; "gerp_plus_plus_31July2014.gz" );
    say $tabix-&gt;header;
    my $iter = $tabix-&gt;query("1:4000005-4000009");
    while ( my $n = $iter-&gt;next ) {
        say $n;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is returned from Bio::DB::HTS::Tabix, the only method you need to care about is 'next'.</p>
<p>Don't go importing this and calling new on it if you value your sanity, it won't work.</p> <h3>Methods</h3>
<dl> 
<dt>&quot;next&quot;</dt> 
<dd>Returns a string with the line from the tabix iterator</dd>
</dl> <h2>AUTHOR</h2>
<p>Alex Hodgkins Rishi Nag &lt;rishi@ebi.ac.uk&gt;</p>

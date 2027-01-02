---
title: "Bio::DB::HTS::Tabix(3)"
name: "bio-db-hts-tabix"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-hts-tabix/"
description: "Bio::DB::HTS::Tabix – Object oriented access to the underlying tbx C methods"
---

<h2>LICENSE</h2>
<p>Copyright [2015-2018] EMBL-European Bioinformatics Institute</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>

<pre>     http://www.apache.org/licenses/LICENSE-2.0
</pre>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p> <h2>NAME</h2>
<p>Bio::DB::HTS::Tabix - Object oriented access to the underlying tbx C methods</p> <h2>SYNOPSIS</h2>
<pre><code>    use feature qw( say );
    use Bio::DB::HTS::Tabix;
    my $tabix = Bio::DB::HTS::Tabix-&gt;new( filename =&gt; "gerp_plus_plus_31July2014.gz" );
    say $tabix-&gt;header;
    my $iter = $tabix-&gt;query("1:4000005-4000009");
    while ( my $n = $iter-&gt;next ) {
        say $n;
    }
    $tabix-&gt;close;</code></pre><h2>DESCRIPTION</h2>
<p>A high level object oriented interface to the htslib tabix (tbx.h) api. Currently it only supports retrieving regions from a tabixed file, because that's all I needed it for.</p> <h3>Attributes</h3>
<dl> 
<dt>&quot;filename&quot;</dt> 
<dd>The gzipped file you want to query. Must have a filename.tbi (the index is not created automatically)</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;header&quot;</dt> 
<dd>Returns all the header lines as a single scalar from the tabixed file</dd> 
<dt>&quot;query&quot;</dt> 
<dd>Takes a single region like: '1:4000005-4000009' or '12:5000000'. The coordinate format is 0 or 1-based for start and stop positions depending on how the Tabix index file was created - by default this is 1. <p>The index for remote files will be downloaded to the system temporary directory by default. Set use_tmp_dir to 0 to download to the current working directory instead.</p> <p>Here are some examples showing Tabix.</p>  <pre>    use Bio::DB::HTS::Tabix;
    my $tabix = Bio::DB::HTS::Tabix-&gt;new(filename =&gt; $file, use_tmp_dir =&gt; 1);
    # Calling region 1
    $iter = $tabix-&gt;query(&quot;1&quot;);
    printf(&quot;Calling region 1\n&quot; );
    while(my $l = $iter-&gt;next) {
      print $l, &quot;\n&quot;;
    }
Gives:
    1       4000000 4000000 -0.972
    1       4000001 4000001 -0.153
    1       4000002 4000002 -2.15
    1       4000003 4000003 -1.17
    1       4000003 4000006 -3.6
    1       4000006 4000007 -6.7
    1       4000007 4000009 -7.9
    #Calling a range
    $iter = $tabix-&gt;query(&quot;1:4000003-4000006&quot;);
gives
    1       4000003 4000003 -1.17
    1       4000003 4000006 -3.6
    1       4000006 4000007 -6.7
    #Calling region 1:4000003 to end of region 1
    $iter = $tabix-&gt;query(&quot;1:4000003&quot;);
gives
    1       4000003 4000003 -1.17
    1       4000003 4000006 -3.6
    1       4000006 4000007 -6.7
    1       4000007 4000009 -7.9
    #Calling single location 1:4000002
    $iter = $tabix-&gt;query(&quot;1:4000002-4000002&quot;);
gives
    1       4000002 4000002 -2.15
    </pre> <p>Returns a Bio::DB::HTS::Tabix::Iterator for the specified region</p> </dd> 
<dt>&quot;seqnames&quot;</dt> 
<dd>Returns an array ref of chromosomes that are in the indexed file</dd>
</dl> <h2>AUTHOR</h2>
<p>Alex Hodgkins Rishi Nag &lt;rishi@ebi.ac.uk&gt;</p>

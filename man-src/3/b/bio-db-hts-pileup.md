---
title: "Bio::DB::HTS::Pileup(3)"
name: "bio-db-hts-pileup"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-hts-pileup/"
description: "Bio::DB::HTS::Pileup – Object passed to pileup() callback"
---

<h2>LICENSE</h2>
<p>Copyright [2015-2018] EMBL-European Bioinformatics Institute</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>

<pre>     http://www.apache.org/licenses/LICENSE-2.0
</pre>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p> <h2>NAME</h2>
<p>Bio::DB::HTS::Pileup -- Object passed to pileup() callback</p> <h2>SYNOPSIS</h2>
<pre><code>See "The generic fetch() and pileup() methods" in Bio::DB::HTS for how this object is passed to pileup callbacks.</code></pre><h2>DESCRIPTION</h2>
<p>A Bio::DB::HTS::Pileup object (or a Bio::DB::HTS::PileupWrapper object) is passed to the callback passed to the Bio::DB::HTS-&gt;<b>pileup()</b> method for each column in a sequence alignment. The only difference between the two is that the latter returns the more convenient Bio::DB::HTS::AlignWrapper objects in response to the <b>alignment()</b> method, at the cost of some performance loss.</p> <h3>Methods</h3>
<dl> 
<dt>$alignment = $pileup-&gt;alignment</dt> 
<dd>Return the Bio::DB::HTS::Alignment or Bio::DB::HTS::AlignWrapper object representing the aligned read.</dd> 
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
</dl> <h2>AUTHOR</h2>
<p>Rishi Nag &lt;rishi@ebi.ac.uk&lt;gt&gt;</p> <h2>SEE ALSO</h2>
<p>Bio::Perl, Bio::DB::HTS, Bio::DB::HTS::Alignment, Bio::DB::HTS::Constants</p>

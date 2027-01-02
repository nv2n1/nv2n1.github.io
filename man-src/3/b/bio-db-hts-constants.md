---
title: "Bio::DB::HTS::Constants(3)"
name: "bio-db-hts-constants"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-hts-constants/"
description: "Bio::DB::HTS::Constants – Constants for use with SAM/BAM"
---

<h2>LICENSE</h2>
<p>Copyright [2015-2018] EMBL-European Bioinformatics Institute</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>

<pre>     http://www.apache.org/licenses/LICENSE-2.0
</pre>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p> <h2>NAME</h2>
<p>Bio::DB::HTS::Constants -- Constants for use with SAM/BAM</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::DB::HTS::Constants;
 my $pad_flag = BAM_CPAD;</code></pre><h2>DESCRIPTION</h2>
<p>This module exports several constants for use with the SAM/BAM module. See the SAM documentation for their interpretation.</p>
<dl> 
<dt>Cigar operations</dt> 
<dd> <pre>  BAM_CIGAR_SHIFT
  BAM_CIGAR_MASK
  BAM_CMATCH
  BAM_CINS
  BAM_CDEL
  BAM_CREF_SKIP
  BAM_CSOFT_CLIP
  BAM_CHARD_CLIP
  BAM_CPAD
    </pre> </dd> 
<dt>FLAGS</dt> 
<dd>A hashref that maps flag values to human-readable names. For example:  <pre> FLAGS-&gt;{0x0008} == 'M_UNMAPPED'
    </pre> </dd> 
<dt>RFLAGS</dt> 
<dd>The reverse of FLAGS:  <pre> RFLAGS-&gt;{M_UNMAPPED} == 0x0008
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Rishi Nag &lt;rishi@ebi.ac.uk&lt;gt&gt;</p> <h2>SEE ALSO</h2>
<p>Bio::Perl, Bio::DB::HTS, Bio::DB::Bam::Alignment</p>

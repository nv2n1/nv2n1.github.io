---
title: "Stone::GB_Sequence(3)"
name: "stone-gb_sequence"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stone-gb_sequence/"
description: "Stone::GB_Sequence – Specialized Access to GenBank Records"
---

<p>Stone::GB_Sequence – Specialized Access to GenBank Records</p> <h2>SYNOPSIS</h2>
<pre><code>  use Boulder::Genbank;  # No need to use Stone::GB_Sequence directly
  $gb = Boulder::Genbank-&gt;newFh qw(M57939 M28274 L36028);
  while ($entry = &lt;$gb&gt;) {
    print "Entry's length is ",$entry-&gt;length,"\n";
    @cds   = $entry-&gt;match_features(-type=&gt;'CDS');
    @exons = $entry-&gt;match_features(-type=&gt;'Exon',-start=&gt;100,-end=&gt;300);
  }
}</code></pre><h2>DESCRIPTION</h2>
<p>Stone::GB_Sequence provides several specialized access methods to the various fields in a GenBank flat file record. You can return the sequence as a Bio::Seq object, or query the sequence for features that match positional or descriptional criteria that you provide.</p> <h2>CONSTRUCTORS</h2>
<p>This class is not intended to be created directly, but via a Boulder::Genbank stream.</p> <h2>METHODS</h2>
<p>In addition to the standard Stone methods and accessors, the following methods are provided. In the synopses, the variable $entry refers to a previously-created Stone::GB_Sequence object.</p> <h3>$length = $entry-&gt;length</h3>
<p>Get the length of the sequence.</p> <h3>$start = $entry-&gt;start</h3>
<p>Get the start position of the sequence, currently always &quot;1&quot;.</p> <h3>$end = $entry-&gt;end</h3>
<p>Get the end position of the sequence, currently always the same as the length.</p> <h3>@feature_list = $entry-&gt;features(-pos=&gt;[50,450],-type=&gt;['CDS','Exon'])</h3>
<p><b>features()</b> will search the entry feature list for those features that meet certain criteria. The criteria are specified using the <b>-pos</b> and/or <b>-type</b> argument names, as shown below.</p>
<dl> 
<dt>-pos</dt> 
<dd>Provide a position or range of positions which the feature must <b>overlap</b>. A single position is specified in this way:  <pre>   -pos =&gt; 1500;         # feature must overlap postion 1500
    </pre> <p>or a range of positions in this way:</p>  <pre>   -pos =&gt; [1000,1500];  # 1000 to 1500 inclusive
    </pre> <p>If no criteria are provided, then <b>features()</b> returns all the features, and is equivalent to calling the <b>Features()</b> accessor.</p> </dd> 
<dt>-type, -types</dt> 
<dd>Filter the list of features by type or a set of types. Matches are case-insensitive, so &quot;exon&quot;, &quot;Exon&quot; and &quot;EXON&quot; are all equivalent. You may call with a single type as in:  <pre>   -type =&gt; 'Exon'
    </pre> <p>or with a list of types, as in</p>  <pre>   -types =&gt; ['Exon','CDS']
    </pre> <p>The names &quot;-type&quot; and &quot;-types&quot; can be used interchangeably.</p> </dd>
</dl> <h3>$seqObj = $entry-&gt;bioSeq;</h3>
<p>Returns a Bio::Seq object from the Bioperl project. Dies with an error message unless the Bio::Seq module is installed.</p> <h2>AUTHOR</h2>
<p>Lincoln D. Stein &lt;lstein@cshl.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 1997-1999, Cold Spring Harbor Laboratory, Cold Spring Harbor NY. This module can be used and distributed on the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Boulder, &lt;Boulder:Genbank&gt;, Stone</p>

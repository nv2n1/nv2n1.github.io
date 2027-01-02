---
title: "Bio::DB::GFF::Aggregator::transcript(3)"
name: "bio-db-gff-aggregator-transcript"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-aggregator-transcript/"
description: "Bio::DB::GFF::Aggregator::transcript – Transcript aggregator"
---

<p>Bio::DB::GFF::Aggregator::transcript -- Transcript aggregator</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::GFF;
  # Open the sequence database
  my $db      = Bio::DB::GFF-&gt;new( -adaptor =&gt; 'dbi:mysql',
                                   -dsn     =&gt; 'dbi:mysql:elegans42',
                                   -aggregator =&gt; ['transcript','clone'],
                                 );
 -------------------------------------------------
 Aggregator method: transcript
 Main method:       transcript
 Sub methods:       exon CDS 5'UTR 3'UTR TSS PolyA
 -------------------------------------------------</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::GFF::Aggregator::transcript is one of the default aggregators, and was written to be compatible with the C elegans GFF files. It aggregates raw &quot;&quot;exon&quot;, &quot;CDS&quot;, &quot;5'UTR&quot;, &quot;3'UTR&quot;, &quot;polyA&quot; and &quot;TSS&quot; features into &quot;transcript&quot; features. For compatibility with the idiosyncrasies of the Sanger GFF format, it expects that the full range of the transcript is contained in a main feature of type &quot;Transcript&quot; (notice the capital &quot;T&quot;).</p>
<p>Internally this module is very simple. To override it with one that recognizes a main feature named &quot;gene&quot;, simply follow this template:</p>

<pre> my $db = Bio::DB::GFF-&gt;new(...etc...)
 my $aggregator = Bio::DB::GFF::Aggregator-&gt;new(-method =&gt; 'transcript',
                                                -main_method =&gt; 'gene',
                                                -sub_parts =&gt; ['exon','CDS']);
 $db-&gt;add_aggregator($aggregator);
</pre> <h3>method</h3>
<pre> Title   : method
 Usage   : $aggregator-&gt;method
 Function: return the method for the composite object
 Returns : the string &quot;transcript&quot;
 Args    : none
 Status  : Public
</pre> <h3>part_names</h3>
<pre> Title   : part_names
 Usage   : $aggregator-&gt;part_names
 Function: return the methods for the sub-parts
 Returns : the list &quot;intron&quot;, &quot;exon&quot; and &quot;CDS&quot;
 Args    : none
 Status  : Public
</pre> <h3>main_name</h3>
<pre> Title   : main_name
 Usage   : $aggregator-&gt;main_name
 Function: return the method for the main component
 Returns : the string &quot;transcript&quot;
 Args    : none
 Status  : Public
</pre> <h2>BUGS</h2>
<p>None reported.</p> <h2>SEE ALSO</h2>
<p>Bio::DB::GFF, Bio::DB::GFF::Aggregator</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

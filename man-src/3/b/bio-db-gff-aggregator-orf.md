---
title: "Bio::DB::GFF::Aggregator::orf(3)"
name: "bio-db-gff-aggregator-orf"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-aggregator-orf/"
description: "Bio::DB::GFF::Aggregator::orf – An aggregator for orf regions"
---

<p>Bio::DB::GFF::Aggregator::orf -- An aggregator for orf regions</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::GFF;
  # Open the sequence database
  my $db      = Bio::DB::GFF-&gt;new( -adaptor =&gt; 'dbi:mysql',
                                   -dsn     =&gt; 'dbi:mysql:elegans42',
                                   -aggregator =&gt; ['orf','clone'],
                                 );
 ---------------------------
 Aggregator method: orf
 Main method:       -none-
 Sub methods:       ORF
 ---------------------------</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::GFF::Aggregator::orf was written to work with the &quot;cds&quot; glyph. GFF files. It aggregates raw &quot;ORF&quot; features into &quot;coding&quot; features. This is basically identical to the &quot;coding&quot; aggregator, except that it looks for features of type &quot;ORF&quot; rather than &quot;cds&quot;.</p> <h3>method</h3>
<pre> Title   : method
 Usage   : $aggregator-&gt;method
 Function: return the method for the composite object
 Returns : the string &quot;orf&quot;
 Args    : none
 Status  : Public
</pre> <h3>part_names</h3>
<pre> Title   : part_names
 Usage   : $aggregator-&gt;part_names
 Function: return the methods for the sub-parts
 Returns : the list &quot;CDS&quot;
 Args    : none
 Status  : Public
</pre> <h2>BUGS</h2>
<p>None reported.</p> <h2>SEE ALSO</h2>
<p>Bio::DB::GFF, Bio::DB::GFF::coding, Bio::DB::GFF::Aggregator, Bio::Graphics::Glyph::cds</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

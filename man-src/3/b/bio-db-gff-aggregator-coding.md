---
title: "Bio::DB::GFF::Aggregator::coding(3)"
name: "bio-db-gff-aggregator-coding"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-aggregator-coding/"
description: "Bio::DB::GFF::Aggregator::coding – The Coding Region Aggregator"
---

<p>Bio::DB::GFF::Aggregator::coding -- The Coding Region Aggregator</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::GFF;
  # Open the sequence database
  my $db      = Bio::DB::GFF-&gt;new( -adaptor =&gt; 'dbi:mysql',
                                   -dsn     =&gt; 'dbi:mysql:elegans42',
                                   -aggregator =&gt; ['coding'],
                                 );
 ------------------------------------------------------------------------
 Aggregator method: coding
 Main method:       mRNA
 Sub methods:       CDS
 ------------------------------------------------------------------------</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::GFF::Aggregator::coding aggregates &quot;CDS&quot; features into a feature called &quot;coding&quot; and was written to be compatible with the Sequence Ontology canonical gene. The CDS features are expected to belong to a parent of type &quot;mRNA,&quot; but the aggregator will work even if this isn't the case.</p> <h3>method</h3>
<pre> Title   : method
 Usage   : $aggregator-&gt;method
 Function: return the method for the composite object
 Returns : the string &quot;coding&quot;
 Args    : none
 Status  : Public
</pre> <h3>part_names</h3>
<pre> Title   : part_names
 Usage   : $aggregator-&gt;part_names
 Function: return the methods for the sub-parts
 Returns : the list (CDS cds)
 Args    : none
 Status  : Public
</pre> <h3>main_name</h3>
<pre> Title   : main_name
 Usage   : $aggregator-&gt;main_name
 Function: return the method for the main component
 Returns : the string &quot;mRNA&quot;
 Args    : none
 Status  : Public
</pre> <h2>BUGS</h2>
<p>None reported.</p> <h2>SEE ALSO</h2>
<p>Bio::DB::GFF, Bio::DB::GFF::Aggregator</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "Bio::DB::GFF::Aggregator::clone(3)"
name: "bio-db-gff-aggregator-clone"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-aggregator-clone/"
description: "Bio::DB::GFF::Aggregator::clone – Clone aggregator"
---

<p>Bio::DB::GFF::Aggregator::clone -- Clone aggregator</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::GFF;
  # Open the sequence database
  my $db      = Bio::DB::GFF-&gt;new( -adaptor =&gt; 'dbi:mysql',
                                   -dsn     =&gt; 'dbi:mysql:elegans42',
                                   -aggregator =&gt; ['transcript','clone'],
                                 );
 ----------------------------------------------------------------------------
 Aggregator method: clone
 Main method:       -none-
 Sub methods:       Clone_left_end Clone_right_end region:Genomic_canonical
 ----------------------------------------------------------------------------</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::GFF::Aggregator::clone is one of the default aggregators, and was written to be compatible with the C elegans GFF files. It aggregates raw &quot;Clone_left_end&quot;, &quot;Clone_right_end&quot;, and &quot;region:Genomic_canonical&quot; features into composite features of type &quot;clone&quot;.</p> <h3>aggregate</h3>
<pre> Title   : aggregate
 Usage   : $features = $a-&gt;aggregate($features,$factory)
 Function: aggregate a feature list into composite features
 Returns : an array reference containing modified features
 Args    : see L&lt;Bio::DB::GFF::Aggregator&gt;
 Status  : Public
</pre>
<p>The WormBase GFF model is unusual in that clones aren't identified as a single feature with start and stop positions, but as two features, a &quot;left end&quot; and a &quot;right end&quot;. One or both of these features may be absent. In order to accommodate this, the aggregator will return undef for the start and/or stop if one or both of the ends are missing.</p> <h3>method</h3>
<pre> Title   : method
 Usage   : $aggregator-&gt;method
 Function: return the method for the composite object
 Returns : the string &quot;clone&quot;
 Args    : none
 Status  : Public
</pre> <h3>part_names</h3>
<pre> Title   : part_names
 Usage   : $aggregator-&gt;part_names
 Function: return the methods for the sub-parts
 Returns : the list (&quot;Clone_left_end&quot;, &quot;Clone_right_end&quot;, &quot;region:Genomic_canonical&quot;)
 Args    : none
 Status  : Public
</pre> <h2>BUGS</h2>
<p>None reported.</p> <h2>SEE ALSO</h2>
<p>Bio::DB::GFF, Bio::DB::GFF::Aggregator</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

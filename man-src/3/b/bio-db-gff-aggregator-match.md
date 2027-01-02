---
title: "Bio::DB::GFF::Aggregator::match(3)"
name: "bio-db-gff-aggregator-match"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-aggregator-match/"
description: "Bio::DB::GFF::Aggregator::match – Match aggregator"
---

<p>Bio::DB::GFF::Aggregator::match -- Match aggregator</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::GFF;
  # Open the sequence database
  my $db      = Bio::DB::GFF-&gt;new( -adaptor =&gt; 'dbi:mysql',
                                   -dsn     =&gt; 'dbi:mysql:elegans42',
                                   -aggregator =&gt; ['match'],
                                 );
 -------------------------------------------------
 Aggregator method: match
 Main method:       match
 Sub methods:       similarity HSP
 -------------------------------------------------</code></pre><h2>DESCRIPTION</h2>
<p>This aggregator is used for Sequence Ontology-compatible gapped alignments, in which there is a single top-level alignment called &quot;match&quot; and a series of subalignments called either &quot;similarity&quot; or &quot;HSP&quot;.</p>
<p>Also see the &quot;alignment&quot; aggregator.</p> <h3>method</h3>
<pre> Title   : method
 Usage   : $aggregator-&gt;method
 Function: return the method for the composite object
 Returns : the string &quot;match&quot;
 Args    : none
 Status  : Public
</pre> <h3>part_names</h3>
<pre> Title   : part_names
 Usage   : $aggregator-&gt;part_names
 Function: return the methods for the sub-parts
 Returns : the list &quot;similarity&quot;, &quot;HSP&quot;
 Args    : none
 Status  : Public
</pre> <h3>main_name</h3>
<pre> Title   : main_name
 Usage   : $aggregator-&gt;main_name
 Function: return the method for the main component
 Returns : the string &quot;match&quot;
 Args    : none
 Status  : Public
</pre> <h2>BUGS</h2>
<p>None reported.</p> <h2>SEE ALSO</h2>
<p>Bio::DB::GFF, Bio::DB::GFF::Aggregator</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

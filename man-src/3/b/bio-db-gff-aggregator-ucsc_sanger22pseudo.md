---
title: "Bio::DB::GFF::Aggregator::ucsc_sanger22pseudo(3)"
name: "bio-db-gff-aggregator-ucsc_sanger22pseudo"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-aggregator-ucsc_sanger22pseudo/"
description: "Bio::DB::GFF::Aggregator::ucsc_sanger22pseudo – UCSC sanger22pseudo aggregator"
---

<p>Bio::DB::GFF::Aggregator::ucsc_sanger22pseudo -- UCSC sanger22pseudo aggregator</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::GFF;
  # Open the sequence database
  my $db      = Bio::DB::GFF-&gt;new( -adaptor =&gt; 'dbi:mysql',
                                   -dsn     =&gt; 'dbi:mysql:elegans42',
                                   -aggregator =&gt; ['transcript','clone'],
                                 );
 -------------------------------------------------
 Aggregator method: sanger22pseudo
 Main method:       transcript
 Sub methods:       sanger22pseudo
 -------------------------------------------------</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::GFF::Aggregator::transcript</p> <h3>method</h3>
<pre> Title   : method
 Usage   : $aggregator-&gt;method
 Function: return the method for the composite object
 Returns : the string &quot;sanger22pseudo&quot;
 Args    : none
 Status  : Public
</pre> <h3>part_names</h3>
<pre> Title   : part_names
 Usage   : $aggregator-&gt;part_names
 Function: return the methods for the sub-parts
 Returns : empty list
 Args    : none
 Status  : Public
</pre> <h3>main_name</h3>
<pre> Title   : main_name
 Usage   : $aggregator-&gt;main_name
 Function: return the method for the main component
 Returns : the string &quot;transcript:sanger22pseudo&quot;
 Args    : none
 Status  : Public
</pre> <h2>BUGS</h2>
<p>None reported.</p> <h2>SEE ALSO</h2>
<p>Bio::DB::GFF, Bio::DB::GFF::Aggregator</p> <h2>AUTHOR</h2>
<p>Allen Day &lt;allenday@ucla.edu&gt;.</p>
<p>Copyright (c) 2002 Allen Day, University of California, Los Angeles.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "Bio::DB::GFF::Aggregator::alignment(3)"
name: "bio-db-gff-aggregator-alignment"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-aggregator-alignment/"
description: "Bio::DB::GFF::Aggregator::alignment – Alignment aggregator"
---

<p>Bio::DB::GFF::Aggregator::alignment -- Alignment aggregator</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::GFF;
  # Open the sequence database
  my $db      = Bio::DB::GFF-&gt;new( -adaptor =&gt; 'dbi:mysql',
                                   -dsn     =&gt; 'dbi:mysql:elegans42',
                                   -aggregator =&gt; ['alignment'],
                                 );
 -----------------------------
 Aggregator method: alignment
 Main method:       (none)
 Sub methods:       nucleotide_match,EST_match,cDNA_match,expressed_sequence_match,
                    translated_nucleotide_match,protein_match,HSP
 -----------------------------</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::GFF::Aggregator::alignment is one of the default aggregators, and was written to be compatible with the C elegans GFF files. It aggregates raw &quot;similarity&quot; features into composite features of type &quot;alignment&quot;. A better name for this class might be &quot;gapped_alignment.&quot;</p>
<p>This aggregator does not insist that there be a single top-level feature that spans one end of the alignment to the other. As a result, it can produce truncated alignments if the entire alignment is not contained within the segment of interest.</p> <h3>aggregate</h3>
<pre> Title   : aggregate
 Usage   : $features = $a-&gt;aggregate($features,$factory)
 Function: aggregate a feature list into composite features
 Returns : an array reference containing modified features
 Args    : see L&lt;Bio::DB::GFF::Aggregator&gt;
 Status  : Public
</pre>
<p>Because of the large number of similarity features, the <b>aggregate()</b> method is overridden in order to perform some optimizations.</p> <h3>method</h3>
<pre> Title   : method
 Usage   : $aggregator-&gt;method
 Function: return the method for the composite object
 Returns : the string &quot;alignment&quot;
 Args    : none
 Status  : Public
</pre> <h3>part_names</h3>
<pre> Title   : part_names
 Usage   : $aggregator-&gt;part_names
 Function: return the methods for the sub-parts
 Returns : the full list of aggregated methods
 Args    : none
 Status  : Public
</pre>

---
title: "Bio::DB::GFF::Aggregator::so_transcript(3)"
name: "bio-db-gff-aggregator-so_transcript"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-aggregator-so_transcript/"
description: "Bio::DB::GFF::Aggregator::so_transcript – Sequence Ontology Transcript"
---

<p>Bio::DB::GFF::Aggregator::so_transcript -- Sequence Ontology Transcript</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::GFF;
  # Open the sequence database
  my $db      = Bio::DB::GFF-&gt;new( -adaptor =&gt; 'dbi:mysql',
                                   -dsn     =&gt; 'dbi:mysql:elegans42',
                                   -aggregator =&gt; ['so_transcript'],
                                 );
 ------------------------------------------------------------------------
 Aggregator method: processed_transcript
 Main method:       mRNA
 Sub methods:       CDS exon five_prime_UTR three_prime_UTR transcription_start_site polyA_site 5'-UTR 3'-UTR
 ------------------------------------------------------------------------</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::GFF::Aggregator::so_transcript is identical to the processed_transcript aggregator, which was designed to be compatible with the Sequence Ontology canonical gene. It aggregates raw &quot;exon,&quot; &quot;CDS&quot;, &quot;five_prime_UTR&quot;, &quot;three_prime_UTR&quot;, &quot;transcription_start_site&quot; and &quot;polyA_site&quot; features into &quot;mRNA&quot; features. The UTRs may also be named &quot;untranslated_region,&quot; &quot;five_prime_untranslated_region,&quot; &quot;three_prime_untranslated_region,&quot;, &quot;5'-UTR,&quot; and other synonyms.</p>
<p>The processed_transcript aggregator is loaded by default, so this is only needed for backward compatibility.</p> <h3>method</h3>
<pre> Title   : method
 Usage   : $aggregator-&gt;method
 Function: return the method for the composite object
 Returns : the string &quot;processed_transcript&quot;
 Args    : none
 Status  : Public
</pre> <h3>part_names</h3>
<pre> Title   : part_names
 Usage   : $aggregator-&gt;part_names
 Function: return the methods for the sub-parts
 Returns : the list CDS 5'-UTR 3'-UTR transcription_start_site polyA_site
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

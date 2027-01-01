---
title: "Bio::Tools::Est2Genome(3)"
name: "bio-tools-est2genome"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-est2genome/"
description: "Bio::Tools::Est2Genome – Parse est2genome output, makes simple Bio::SeqFeature::Generic objects"
---

<p>Bio::Tools::Est2Genome – Parse est2genome output, makes simple Bio::SeqFeature::Generic objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Tools::Est2Genome;
  my $featureiter = Bio::Tools::Est2Genome-&gt;new(-file =&gt; 'output.est2genome');
  # This is going to be fixed to use the SeqAnalysisI next_feature
  # Method eventually when we have the objects to put the data in
  # properly
  while( my $f = $featureiter-&gt;parse_next_gene ) {
   # process Bio::SeqFeature::Generic objects here
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module is a parser for &quot;est2genome&quot; [EMBOSS] alignments of est/cdna sequence to genomic DNA. This is generally accepted as the best program for predicting splice sites based on est/dnas (as far as I know).</p>
<p>This module currently does not try pull out the ungapped alignments (Segment) but may in the future.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tools::Est2Genome-&gt;new();
 Function: Builds a new Bio::Tools::Est2Genome object
 Returns : an instance of Bio::Tools::Est2Genome
 Args    : -file =&gt; 'output.est2genome' or
           -fh   =&gt; \*EST2GENOMEOUTPUT
           -genomefirst =&gt; 1  # genome was the first input (not standard)
</pre> <h3>analysis_method</h3>
<pre> Usage     : $sim4-&gt;analysis_method();
 Purpose   : Inherited method. Overridden to ensure that the name matches
             /est2genome/i.
 Returns   : String
 Argument  : n/a
</pre> <h3>parse_next_gene</h3>
<pre> Title   : parse_next_gene
 Usage   : @gene = $est2genome_result-&gt;parse_next_gene;
           foreach $exon (@exons) {
               # do something
           }
 Function: Parses the next alignments of the est2genome result file and
           returns the found exons as an array of
           Bio::SeqFeature::SimilarityPair objects. Call
           this method repeatedly until an empty array is returned to get the
           results for all alignments.
           The $exon-&gt;seq_id() attribute will be set to the identifier of the
           respective sequence for both sequences.
           The length is accessible via the seqlength()
           attribute of $exon-&gt;query() and
           $exon-&gt;est_hit().
 Returns : An array (or array reference) of Bio::SeqFeature::SimilarityPair and Bio::SeqFeature::Generic objects
           or Bio::SeqFeature::Gene::GeneStructure
 Args    : flag(1/0) indicating to return Bio::SeqFeature::Gene::GeneStructure or Bio::SeqFeature::SimilarityPair
           defaults to 0
</pre> <h3>next_feature</h3>
<pre> Title   : next_feature
 Usage   : $seqfeature = $obj-&gt;next_feature();
 Function: Returns the next feature available in the analysis result, or
           undef if there are no more features.
 Example :
 Returns : A Bio::SeqFeatureI implementing object, or undef if there are no
           more features.
 Args    : none
</pre>

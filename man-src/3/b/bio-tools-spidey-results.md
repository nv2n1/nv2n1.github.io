---
title: "Bio::Tools::Spidey::Results(3)"
name: "bio-tools-spidey-results"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-spidey-results/"
description: "Bio::Tools::Spidey::Results – Results of a Spidey run"
---

<p>Bio::Tools::Spidey::Results – Results of a Spidey run</p> <h2>SYNOPSIS</h2>
<pre><code>   use Bio::Tools::Spidey::Results;
        my $spidey = Bio::Tools::Spidey::Results-&gt;new(-file =&gt; 'result.spidey' );
        # or
        my $spidey = Bio::Tools::Spidey::Results-&gt;new( -fh   =&gt; \*INPUT );
        # get the exons before doing anything else
        my $exonset = $spidey-&gt;next_exonset();
        # parse the results
        my @exons = $exonset-&gt;sub_SeqFeature();
        print "Total no of Exons: ", scalar(@exons), "\n";
        print "Genomic sequence length: ", $spidey-&gt;genomic_dna_length(), "\n";
        # $exonset is-a Bio::SeqFeature::Generic with Bio::Tools::Spidey::Exons
        # as sub features
        print "Delimited on sequence ", $exonset-&gt;seq_id(), " from ", 
                $exonset-&gt;start(), " to ", $exonset-&gt;end(), "\n";
        foreach my $exon ( $exonset-&gt;sub_SeqFeature() ) {
                # $exon is-a Bio::SeqFeature::FeaturePair
                print "Exon from ", $exon-&gt;start, " to ", $exon-&gt;end, 
                        " on strand ", $exon-&gt;strand(), "\n";
                # you can get out what it matched using the est_hit attribute
                my $homol = $exon-&gt;est_hit();
                print "Matched to sequence ", $homol-&gt;seq_id, 
                        " at ", $homol-&gt;start," to ", $homol-&gt;end, "\n";
        }
        # essential if you gave a filename at initialization (otherwise 
        # the file stays open)
        $spidey-&gt;close();</code></pre><h2>DESCRIPTION</h2>
<p>The spidey module provides a parser and results object for spidey output. The spidey results are specialised types of SeqFeatures, meaning you can add them to AnnSeq objects fine, and manipulate them in the &quot;normal&quot; seqfeature manner.</p>
<p>The spidey Exon objects are Bio::SeqFeature::FeaturePair inherited objects. The $esthit = $exon-&gt;<b>est_hit()</b> is the alignment as a feature on the matching object (normally, a cDNA), in which the start/end points are where the hit lies.</p>
<p>To make this module work sensibly you need to run</p>

<pre>     spidey -i genomic.fasta -m cDNA.fasta
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ryan Golhar</h2>
<p>Email golharam@umdnj.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>analysis_method</h3>
<pre> Usage     : $spidey-&gt;analysis_method();
 Purpose   : Inherited method. Overridden to ensure that the name matches
             /Spidey/i.
 Returns   : String
 Argument  : n/a
</pre> <h3>parse_next_alignment</h3>
<pre> Title   : parse_next_alignment
 Usage   : @exons = $spidey_result-&gt;parse_next_alignment;
           foreach $exon (@exons) {
               # do something
           }
 Function: Parses the next alignment of the Spidey result file and returns the
           found exons as an array of Bio::Tools::Spidey::Exon objects. Call
           this method repeatedly until an empty array is returned to get the
           results for all alignments.
 Example :
 Returns : An array of Bio::Tools::Spidey::Exon objects
 Args    :
</pre> <h3>next_exonset</h3>
<pre>  Title   : next_exonset
  Usage   : $exonset = $spidey_result-&gt;parse_next_exonset;
         print &quot;Exons start at &quot;, $exonset-&gt;start(), 
        &quot;and end at &quot;, $exonset-&gt;end(), &quot;\n&quot;;
         for $exon ($exonset-&gt;sub_SeqFeature()) {
            # do something
         }
  Function: Parses the next alignment of the Spidey result file and returns the
       set of exons as a container of features. The container is itself
       a Bio::SeqFeature::Generic object, with the Bio::Tools::Spidey::Exon
       objects as sub features. Start, end, and strand of the container
       will represent the total region covered by the exons of this set.
      See the documentation of parse_next_alignment() for further
      reference about parsing and how the information is stored.
 Example : 
 Returns : An Bio::SeqFeature::Generic object holding Bio::Tools::Spidey::Exon
          objects as sub features.
 Args    :
</pre> <h3>next_feature</h3>
<pre>  Title   : next_feature
  Usage   : while($exonset = $spidey-&gt;next_feature()) {
            # do something
           }
  Function: Does the same as L&lt;next_exonset()&gt;. See there for documentation of
      the functionality. Call this method repeatedly until FALSE is
      returned.
      The returned object is actually a SeqFeatureI implementing object.
      This method is required for classes implementing the
      SeqAnalysisParserI interface, and is merely an alias for 
      next_exonset() at present.
  Example :
  Returns : A Bio::SeqFeature::Generic object.
  Args    :
</pre> <h3>genomic_dna_length</h3>
<pre>    Title   : genomic_dna_length
    Usage   : $spidey-&gt;genomic_dna_length();
    Function: Returns the length of the genomic DNA used in this Spidey result
    Example :
    Returns : An integer value.
    Args    :
</pre> <h3>splicesites</h3>
<pre>    Title   : splicesites
    Usage   : $spidey-&gt;splicesites();
    Function: Returns the number of splice sites found in this Spidey result
    Example :
    Returns : An integer value.
    Args    :
</pre> <h3>est_coverage</h3>
<pre>    Title   : est_coverage
    Usage   : $spidey-&gt;est_coverage();
    Function: Returns the percent of est coverage in this Spidey result
    Example :
    Returns : An integer value.
    Args    :
</pre> <h3>overall_percentage_id</h3>
<pre>    Title   : overall_percentage_id
    Usage   : $spidey-&gt;overall_percentage_id();
    Function: Returns the overall percent id in this Spidey result
    Example :
    Returns : An float value.
    Args    :
</pre> <h3>missing_mrna_ends</h3>
<pre>    Title   : missing_mrna_ends
    Usage   : $spidey-&gt;missing_mrna_ends();
    Function: Returns left/right/neither from Spidey
    Example :
    Returns : A string value.
    Args    :
</pre>

---
title: "Bio::Tools::Sim4::Results(3)"
name: "bio-tools-sim4-results"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-sim4-results/"
description: "Bio::Tools::Sim4::Results – Results of one Sim4 run"
---

<p>Bio::Tools::Sim4::Results – Results of one Sim4 run</p> <h2>SYNOPSIS</h2>
<pre><code>   # to preset the order of EST and genomic file as given on the sim4 
   # command line:
   my $sim4 = Bio::Tools::Sim4::Results-&gt;new(-file =&gt; 'result.sim4',
                                             -estfirst =&gt; 1);
   # to let the order be determined automatically (by length comparison):
   $sim4 = Bio::Tools::Sim4::Results-&gt;new( -file =&gt; 'sim4.results' );
   # filehandle:
   $sim4 = Bio::Tools::Sim4::Results-&gt;new( -fh   =&gt; \*INPUT );
   # parse the results
   while(my $exonset = $sim4-&gt;next_exonset()) {
       # $exonset is-a Bio::SeqFeature::Generic with Bio::Tools::Sim4::Exons
       # as sub features
       print "Delimited on sequence ", $exonset-&gt;seq_id(), 
             "from ", $exonset-&gt;start(), " to ", $exonset-&gt;end(), "\n";
       foreach my $exon ( $exonset-&gt;sub_SeqFeature() ) {
          # $exon is-a Bio::SeqFeature::FeaturePair
          print "Exon from ", $exon-&gt;start, " to ", $exon-&gt;end, 
                " on strand ", $exon-&gt;strand(), "\n";
          # you can get out what it matched using the est_hit attribute
          my $homol = $exon-&gt;est_hit();
          print "Matched to sequence ", $homol-&gt;seq_id, 
                " at ", $homol-&gt;start," to ", $homol-&gt;end, "\n";
      }
   }
   # essential if you gave a filename at initialization (otherwise the file
   # stays open)
   $sim4-&gt;close();</code></pre><h2>DESCRIPTION</h2>
<p>The sim4 module provides a parser and results object for sim4 output. The sim4 results are specialised types of SeqFeatures, meaning you can add them to AnnSeq objects fine, and manipulate them in the &quot;normal&quot; seqfeature manner.</p>
<p>The sim4 Exon objects are Bio::SeqFeature::FeaturePair inherited objects. The $esthit = $exon-&gt;<b>est_hit()</b> is the alignment as a feature on the matching object (normally, an EST), in which the start/end points are where the hit lies.</p>
<p>To make this module work sensibly you need to run</p>

<pre>     sim4 genomic.fasta est.database.fasta
or
     sim4 est.fasta genomic.database.fasta
</pre>
<p>To get the sequence identifiers recorded for the first sequence, too, use A=4 as output option for sim4.</p>
<p>One fiddle here is that there are only two real possibilities to the matching criteria: either one sequence needs reversing or not. Because of this, it is impossible to tell whether the match is in the forward or reverse strand of the genomic DNA. We solve this here by assuming that the genomic DNA is always forward. As a consequence, the strand attribute of the matching EST is unknown, and the strand attribute of the genomic DNA (i.e., the Exon object) will reflect the direction of the hit.</p>
<p>See the documentation of <b>parse_next_alignment()</b> for abilities of the parser to deal with the different output format options of sim4.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney, Hilmar Lapp</h2>
<p>Ewan Birney &lt;birney-at-sanger.ac.uk&gt; Hilmar Lapp &lt;hlapp-at-gmx.net&gt; or &lt;hilmar.lapp-at-pharma.novartis.com&gt;.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>analysis_method</h3>
<pre> Usage     : $sim4-&gt;analysis_method();
 Purpose   : Inherited method. Overridden to ensure that the name matches
             /sim4/i.
 Returns   : String
 Argument  : n/a
</pre> <h3>parse_next_alignment</h3>
<pre> Title   : parse_next_alignment
 Usage   : @exons = $sim4_result-&gt;parse_next_alignment;
           foreach $exon (@exons) {
               # do something
           }
 Function: Parses the next alignment of the Sim4 result file and returns the
           found exons as an array of Bio::Tools::Sim4::Exon objects. Call
           this method repeatedly until an empty array is returned to get the
           results for all alignments.
           The $exon-&gt;seq_id() attribute will be set to the identifier of the
           respective sequence for both sequences if A=4 was used in the sim4
           run, and otherwise for the second sequence only. If the output does
           not contain the identifier, the filename stripped of path and 
           extension is used instead. In addition, the full filename 
           will be recorded for both features ($exon inherits off 
           Bio::SeqFeature::SimilarityPair) as tag 'filename'. The length
           is accessible via the seqlength() attribute of $exon-&gt;query() and
           $exon-&gt;est_hit().
           Note that this method is capable of dealing with outputs generated
           with format 0,1,3, and 4 (via the A=n option to sim4). It
           automatically determines which of the two sequences has been 
           reversed, and adjusts the coordinates for that sequence. It will
           also detect whether the EST sequence(s) were given as first or as
           second file to sim4, unless this has been specified at creation
           time of the object.
 Example :
 Returns : An array of Bio::Tools::Sim4::Exon objects
 Args    :
</pre> <h3>next_exonset</h3>
<pre> Title   : next_exonset
 Usage   : $exonset = $sim4_result-&gt;parse_next_exonset;
           print &quot;Exons start at &quot;, $exonset-&gt;start(), 
                 &quot;and end at &quot;, $exonset-&gt;end(), &quot;\n&quot;;
           foreach $exon ($exonset-&gt;sub_SeqFeature()) {
               # do something
           }
 Function: Parses the next alignment of the Sim4 result file and returns the
           set of exons as a container of features. The container is itself
           a Bio::SeqFeature::Generic object, with the Bio::Tools::Sim4::Exon
           objects as sub features. Start, end, and strand of the container
           will represent the total region covered by the exons of this set.
           See the documentation of parse_next_alignment() for further
           reference about parsing and how the information is stored.
 Example : 
 Returns : An Bio::SeqFeature::Generic object holding Bio::Tools::Sim4::Exon
           objects as sub features.
 Args    :
</pre> <h3>next_feature</h3>
<pre> Title   : next_feature
 Usage   : while($exonset = $sim4-&gt;next_feature()) {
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
</pre>

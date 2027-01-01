---
title: "Bio::Tools::Eponine(3)"
name: "bio-tools-eponine"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-eponine/"
description: "Bio::Tools::Eponine – Results of one Eponine run"
---

<p>Bio::Tools::Eponine – Results of one Eponine run</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::Tools::Eponine;
 use strict;
    my $seq = "/data/seq.fa";
    my $threshold  = "0.999";
    my @params = ( -seq =&gt; $seq,
                   -threshold =&gt; $threshold);
   my $factory = Bio::Tools::Run::Eponine-&gt;new(@params);
     # run eponine against fasta 
        my $r = $factory-&gt;run_eponine($seq);
        my $parser = Bio::Tools::Eponine-&gt;new($r);
       while (my $feat = $parser-&gt;next_prediction){
                #$feat contains array of SeqFeature
               foreach my $orf($feat) {
                   print $orf-&gt;seq_id. "\n";
               }
       }</code></pre><h2>DESCRIPTION</h2>
<p>Parser for Eponine, a probabilistic transcription start site detector optimized for mammalian genomic sequence. This module inherits off Bio::Tools::AnalysisResult and therefore implements Bio::SeqAnalysisParserI (see Bio::Tools::AnalysisResult and Bio::SeqAnalysisParserI).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Tania Oh</h2>
<p>&lt;gisoht-at-nus.edu.sg&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>analysis_method</h3>
<pre> Usage     : $mzef-&gt;analysis_method();
 Purpose   : Inherited method. Overridden to ensure that the name matches
             /mzef/i.
 Returns   : String
 Argument  : n/a
</pre> <h3>next_feature</h3>
<pre> Title   : next_feature
 Usage   : while($gene = $mzef-&gt;next_feature()) {
                  # do something
           }
 Function: Returns the next gene structure prediction of the MZEF result
           file. Call this method repeatedly until FALSE is returned.
           The returned object is actually a SeqFeatureI implementing object.
           This method is required for classes implementing the
           SeqAnalysisParserI interface, and is merely an alias for 
           next_prediction() at present.
           Note that with the present version of MZEF there will only be one
           object returned, because MZEF does not predict individual genes
           but just potential internal exons.
 Example :
 Returns : A Bio::Tools::Prediction::Gene object.
 Args    :
</pre> <h3>next_prediction</h3>
<pre> Title   : next_prediction
 Usage   : while($gene = $mzef-&gt;next_prediction()) {
                  # do something
           }
 Function: Returns the next gene structure prediction of the MZEF result
           file. Call this method repeatedly until FALSE is returned.
           Note that with the present version of MZEF there will only be one
           object returned, because MZEF does not predict individual genes
           but just potential internal exons.
 Example :
 Returns : A Bio::Tools::Prediction::Gene object.
 Args    :
</pre> <h3>_parse_predictions</h3>
<pre> Title   : _parse_predictions()
 Usage   : $obj-&gt;_parse_predictions()
 Function: Parses the prediction section. Automatically called by
           next_prediction() if not yet done.
 Example :
 Returns :
</pre> <h3>create_feature</h3>
<pre>    Title   :   create_feature
    Usage   :   obj-&gt;create_feature($feature)
    Function:   Returns an array of features
    Returns :   Returns an array of features
    Args    :   none
</pre> <h3>_prediction</h3>
<pre> Title   : _prediction()
 Usage   : $gene = $obj-&gt;_prediction()
 Function: internal
 Example :
 Returns :
</pre> <h3>_predictions_parsed</h3>
<pre> Title   : _predictions_parsed
 Usage   : $obj-&gt;_predictions_parsed
 Function: internal
 Example :
 Returns : TRUE or FALSE
</pre>

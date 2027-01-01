---
title: "Bio::Tools::MZEF(3)"
name: "bio-tools-mzef"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-mzef/"
description: "Bio::Tools::MZEF – Results of one MZEF run"
---

<p>Bio::Tools::MZEF – Results of one MZEF run</p> <h2>SYNOPSIS</h2>
<pre><code>   $mzef = Bio::Tools::MZEF-&gt;new(-file =&gt; 'result.mzef');
   # filehandle:
   $mzef = Bio::Tools::MZEF-&gt;new( -fh  =&gt; \*INPUT );
   # to indicate that the sequence was reversed prior to feeding it to MZEF
   # and that you want to have this reflected in the strand() attribute of 
   # the exons, as well have the coordinates translated to the non-reversed
   # sequence
   $mzef = Bio::Tools::MZEF-&gt;new( -file   =&gt; 'result.mzef',
                                  -strand =&gt; -1 );
   # parse the results
   # note: this class is-a Bio::Tools::AnalysisResult which implements
   # Bio::SeqAnalysisParserI, i.e., $genscan-&gt;next_feature() is the same
   while($gene = $mzef-&gt;next_prediction()) {
       # $gene is an instance of Bio::Tools::Prediction::Gene
       # $gene-&gt;exons() returns an array of 
       # Bio::Tools::Prediction::Exon objects
       # all exons:
       @exon_arr = $gene-&gt;exons();
       # internal exons only
       @intrl_exons = $gene-&gt;exons('Internal');
       # note that presently MZEF predicts only internal exons!
   }
   # essential if you gave a filename at initialization (otherwise the file
   # will stay open)
   $mzef-&gt;close();</code></pre><h2>DESCRIPTION</h2>
<p>The MZEF module provides a parser for MZEF gene structure prediction output.</p>
<p>This module inherits off Bio::Tools::AnalysisResult and therefore implements Bio::SeqAnalysisParserI.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Hilmar Lapp</h2>
<p>Email hlapp-at-gmx.net (or hilmar.lapp-at-pharma.novartis.com)</p> <h2>APPENDIX</h2>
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
</pre> <h3>_prediction</h3>
<pre> Title   : _prediction()
 Usage   : $gene = $obj-&gt;_prediction()
 Function: internal
 Example :
 Returns :
</pre> <h3>_add_prediction</h3>
<pre> Title   : _add_prediction()
 Usage   : $obj-&gt;_add_prediction($gene)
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

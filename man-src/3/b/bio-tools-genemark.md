---
title: "Bio::Tools::Genemark(3)"
name: "bio-tools-genemark"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-genemark/"
description: "Bio::Tools::Genemark – Results of one Genemark run"
---

<p>Bio::Tools::Genemark – Results of one Genemark run</p> <h2>SYNOPSIS</h2>
<pre><code>   $Genemark = Bio::Tools::Genemark-&gt;new(-file =&gt; 'result.Genemark');
   # filehandle:
   $Genemark = Bio::Tools::Genemark-&gt;new( -fh  =&gt; \*INPUT );
   # parse the results
   # note: this class is-a Bio::Tools::AnalysisResult which implements
   # Bio::SeqAnalysisParserI, i.e., $Genemark-&gt;next_feature() is the same
   while($gene = $Genemark-&gt;next_prediction()) {
       # $gene is an instance of Bio::Tools::Prediction::Gene, which inherits
       # off Bio::SeqFeature::Gene::Transcript.
       #
       # $gene-&gt;exons() returns an array of
       # Bio::Tools::Prediction::Exon objects
       # all exons:
       @exon_arr = $gene-&gt;exons();
       # initial exons only
       @init_exons = $gene-&gt;exons('Initial');
       # internal exons only
       @intrl_exons = $gene-&gt;exons('Internal');
       # terminal exons only
       @term_exons = $gene-&gt;exons('Terminal');
       # singleton exons:
       ($single_exon) = $gene-&gt;exons();
   }
   # essential if you gave a filename at initialization (otherwise the file
   # will stay open)
   $Genemark-&gt;close();</code></pre><h2>DESCRIPTION</h2>
<p>The Genemark module provides a parser for Genemark gene structure prediction output. It parses one gene prediction into a Bio::SeqFeature::Gene::Transcript- derived object.</p>
<p>This module has been developed around genemark.hmm for eukaryots v2.2a and will probably not work with other versions.</p>
<p>This module also implements the Bio::SeqAnalysisParserI interface, and thus can be used wherever such an object fits. See Bio::SeqAnalysisParserI.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Hilmar Lapp, Mark Fiers</h2>
<p>Email hlapp@gmx.net <br/> m.w.e.j.fiers@plant.wag-ur.nl</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tools::Genemark-&gt;new();
 Function: Builds a new Bio::Tools::Genemark object
 Returns : an instance of Bio::Tools::Genemark
 Args    : seqname
</pre> <h3>analysis_method</h3>
<pre> Usage     : $Genemark-&gt;analysis_method();
 Purpose   : Inherited method. Overridden to ensure that the name matches
             /GeneMark.hmm/i.
 Returns   : String
 Argument  : n/a
</pre> <h3>next_feature</h3>
<pre> Title   : next_feature
 Usage   : while($gene = $Genemark-&gt;next_feature()) {
                  # do something
           }
 Function: Returns the next gene structure prediction of the Genemark result
           file. Call this method repeatedly until FALSE is returned.
           The returned object is actually a SeqFeatureI implementing object.
           This method is required for classes implementing the
           SeqAnalysisParserI interface, and is merely an alias for
           next_prediction() at present.
 Example :
 Returns : A Bio::Tools::Prediction::Gene object.
 Args    :
</pre> <h3>next_prediction</h3>
<pre> Title   : next_prediction
 Usage   : while($gene = $Genemark-&gt;next_prediction()) {
                  # do something
           }
 Function: Returns the next gene structure prediction of the Genemark result
           file. Call this method repeatedly until FALSE is returned.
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
</pre> <h3>_has_cds</h3>
<pre> Title   : _has_cds()
 Usage   : $obj-&gt;_has_cds()
 Function: Whether or not the result contains the predicted CDSs, too.
 Example :
 Returns : TRUE or FALSE
</pre> <h3>_read_fasta_seq</h3>
<pre> Title   : _read_fasta_seq()
 Usage   : ($id,$seqstr) = $obj-&gt;_read_fasta_seq();
 Function: Simple but specialised FASTA format sequence reader. Uses
           $self-&gt;_readline() to retrieve input, and is able to strip off
           the traling description lines.
 Example :
 Returns : An array of two elements.
</pre> <h3>_seqname</h3>
<pre> Title   : _seqname
 Usage   : $obj-&gt;_seqname($seqname)
 Function: internal
 Example :
 Returns : String
</pre>

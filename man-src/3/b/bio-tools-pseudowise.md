---
title: "Bio::Tools::Pseudowise(3)"
name: "bio-tools-pseudowise"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-pseudowise/"
description: "Bio::Tools::Pseudowise – Results of one Pseudowise run"
---

<p>Bio::Tools::Pseudowise – Results of one Pseudowise run</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Tools::Pseudowise;
  my $parser = Bio::Tools::Pseudowise-&gt;new(-file=&gt;"pw.out");
  while(my $feat = $parser-&gt;next_result){
      push @feat, $feat;
  }</code></pre><h2>DESCRIPTION</h2>
<p>Pseudowise is a pseudogene prediction program written by Ewan Birney as part of the Wise Package. This module is the parser for the output of the program.</p>
<p>http://www.sanger.ac.uk/software/wise2</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Previous committed by the Fugu Team</p>
<p>Re-written by Jason Stajich jason-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>analysis_method</h3>
<pre> Usage     : $pseudowise-&gt;analysis_method();
 Purpose   : Inherited method. Overridden to ensure that the name matches
             /pseudowise/i.
 Returns   : String
 Argument  : n/a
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
<p>See Also Bio::SeqFeatureI</p> <h3>next_prediction</h3>
<pre> Title   : next_prediction
 Usage   : while($gene = $pseudowise-&gt;next_prediction()) {
                  # do something
           }
 Function: Returns the gene of the Pseudowise result
           file. Call this method repeatedly until FALSE is returned.
 Example :
 Returns : a Bio::SeqFeature::Generic 
 Args    : none
</pre>
<p>See Also Bio::SeqFeature::Generic</p> <h3>_parse_predictions</h3>
<pre> Title   : _parse_predictions()
 Usage   : $obj-&gt;_parse_predictions()
 Function: Parses the prediction section. Automatically called by
           next_prediction() if not yet done.
 Example :
 Returns :
</pre> <h2>_prediction</h2>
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

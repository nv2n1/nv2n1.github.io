---
title: "Bio::Tools::Grail(3)"
name: "bio-tools-grail"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-grail/"
description: "Bio::Tools::Grail – Results of one Grail run"
---

<p>Bio::Tools::Grail – Results of one Grail run</p> <h2>SYNOPSIS</h2>
<pre><code>   $grail = Bio::Tools::Grail-&gt;new(-file =&gt; 'result.grail');
   # filehandle:
   $grail = Bio::Tools::Grail-&gt;new( -fh  =&gt; \*INPUT );
   # parse the results
   while($gene = $grail-&gt;next_prediction()) {
       # $gene is an instance of Bio::Tools::Prediction::Gene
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
       # singleton exons only -- should be same as $gene-&gt;exons() because
       # there are no other exons supposed to exist in this structure
       @single_exons = $gene-&gt;exons('Single');
   }
   # essential if you gave a filename at initialization (otherwise the file
   # will stay open)
   $genscan-&gt;close();</code></pre><h2>DESCRIPTION</h2>
<p>The Grail module provides a parser for Grail gene structure prediction output.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_prediction</h3>
<pre> Title   : next_prediction
 Usage   : while($gene = $grail-&gt;next_prediction()) {
                  # do something
           }
 Function: Returns the next gene structure prediction of the Grail result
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
</pre>

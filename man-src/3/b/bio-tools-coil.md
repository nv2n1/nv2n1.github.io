---
title: "Bio::Tools::Coil(3)"
name: "bio-tools-coil"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-coil/"
description: "Bio::Tools::Coil – parser for Coil output"
---

<p>Bio::Tools::Coil – parser for Coil output</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::Tools::Coil
 my $parser = Bio::Tools::Coil-&gt;new();
 while( my $sp_feat = $parser-&gt;next_result($file) ) {
       #do something
       #eg
       push @sp_feat, $sp_feat;
 }</code></pre><h2>DESCRIPTION</h2>
<pre> Parser for Coil output
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<pre> User feedback is an integral part of the evolution of this and other
 Bioperl modules. Send your comments and suggestions preferably to
 the Bioperl mailing list.  Your participation is much appreciated.
  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<pre> Based on the EnsEMBL module Bio::EnsEMBL::Pipeline::Runnable::Protein::Coil
 originally written by Marc Sohrmann (ms2@sanger.ac.uk)
 Written in BioPipe by Balamurugan Kumarasamy &lt;savikalpa@fugu-sg.org&gt;
# Please direct questions and support issues to &lt;bioperl-l@bioperl.org&gt; 
#
 Cared for by the Fugu Informatics team (fuguteam@fugu-sg.org)
</pre> <h2>APPENDIX</h2>
<pre> The rest of the documentation details each of the object methods.
 Internal methods are usually preceded with a _
</pre> <h3>parse_results</h3>
<pre> Title   : parse_results
 Usage   : obj-&gt;parse_results
 Function: Parses the coil output. Automatically called by
           next_result() if not yet done.
 Example :
 Returns :
</pre> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : while($feat = $coil-&gt;next_result($file)) {
                  # do something
           }
 Function: Returns the next protein feature of the coil output file
 Returns : 
 Args    :
</pre> <h3>_result</h3>
<pre> Title   : _result
 Usage   : $feat = $obj-&gt;_result()
 Function: internal
 Example :
 Returns :
</pre> <h3>_add_prediction</h3>
<pre> Title   : _add_prediction()
 Usage   : $obj-&gt;_add_prediction($feat)
 Function: internal
 Example :
 Returns :
</pre> <h3>_predictions_parsed</h3>
<pre> Title   : _predictions_parsed
 Usage   : $obj-&gt;_predictions_parsed
 Function: internal
 Example :
 Returns : TRUE or FALSE
</pre> <h3>create_feature</h3>
<pre> Title   : create_feature
 Usage   : obj-&gt;create_feature(\%feature)
 Function: Internal(not to be used directly)
 Returns :
 Args    :
</pre> <h3>_read_fasta</h3>
<pre> Title   : _read_fasta
 Usage   : obj-&gt;_read_fasta($file)
 Function: Internal(not to be used directly)
 Returns :
 Args    :
</pre>

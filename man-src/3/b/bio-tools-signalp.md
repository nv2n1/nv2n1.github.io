---
title: "Bio::Tools::Signalp(3)"
name: "bio-tools-signalp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-signalp/"
description: "Bio::Tools::Signalp – parser for Signalp output"
---

<p>Bio::Tools::Signalp – parser for Signalp output</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::Tools::Signalp;
 my $parser = Bio::Tools::Signalp-&gt;new(-fh =&gt;$filehandle );
 while( my $sp_feat = $parser-&gt;next_result ) {
   if ($sp_feat-&gt;score &gt; 0.9) {
      push @likely_sigpep, $sp_feat;
   }
 }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SignalP&quot; predicts the presence and location of signal peptide cleavage sites in amino acid sequences.</p>
<p>Bio::Tools::Signalp parses the output of &quot;SignalP&quot; to provide a Bio::SeqFeature::Generic object describing the signal peptide found, if any. It returns a variety of tags extracted from the NN and HMM analysis. Most importantly, the score() attribute contains the NN probability of this being a true signal peptide.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<pre> User feedback is an integral part of the evolution of this and other
 Bioperl modules. Send your comments and suggestions preferably to
 the Bioperl mailing list.  Your participation is much appreciated.
  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted va the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p># Please direct questions and support issues to <i>bioperl-l@bioperl.org</i></p>
<p>Based on the EnsEMBL module Bio::EnsEMBL::Pipeline::Runnable::Protein::Signalp originally written by Marc Sohrmann (ms2_AT_sanger.ac.uk). Written in BioPipe by Balamurugan Kumarasamy savikalpa_AT_fugu-sg.org. Cared for by the Fugu Informatics team (fuguteam_AT_fugu-sg.org)</p> <h2>CONTRIBUTORS</h2>
<p>Torsten Seemann - torsten.seemann AT infotech.monash.edu.au</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tools::Signalp-&gt;new();
 Function: Builds a new Bio::Tools::Signalp object
 Returns : Bio::Tools::Signalp
 Args    : -fh/-file =&gt; $val, # for initing input, see Bio::Root::IO
</pre> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : my $feat = $signalp-&gt;next_result
 Function: Get the next result set from parser data
 Returns : Bio::SeqFeature::Generic
 Args    : none
</pre> <h3>_parse_hmm_result</h3>
<pre> Title   : _parse_hmm_result
 Usage   : $self-&gt;_parse_hmm_result(\%feature)
 Function: Internal (not to be used directly)
 Returns : hash of feature values
 Args    : hash of more feature values
</pre> <h3>_create_feature</h3>
<pre> Title   : _create_feature
 Usage   : $self-&gt;create_feature(\%feature)
 Function: Internal (not to be used directly)
 Returns : hash of feature values
 Args    : hash of more feature values
</pre> <h3>_seqname</h3>
<pre> Title   : _seqname
 Usage   : $self-&gt;_seqname($name)
 Function: Internal (not to be used directly)
 Returns :
 Args    :
</pre> <h3>_fact1</h3>
<pre> Title   : _fact1
 Usage   : $self-&gt;fact1($fact1)
 Function: Internal (not to be used directly)
 Returns : 
 Args    :
</pre>

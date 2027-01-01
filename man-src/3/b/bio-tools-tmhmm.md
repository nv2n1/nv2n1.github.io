---
title: "Bio::Tools::Tmhmm(3)"
name: "bio-tools-tmhmm"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-tmhmm/"
description: "Bio::Tools::Tmhmm – parse TMHMM output (TransMembrane HMM)"
---

<p>Bio::Tools::Tmhmm – parse TMHMM output (TransMembrane HMM)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Tools::Tmhmm;
  my $parser = Bio::Tools::Tmhmm-&gt;new(-fh =&gt; $filehandle );
  while ( my $tmhmm_feat = $parser-&gt;next_result ) {
     # do something, e.g.
     push @tmhmm_feat, $tmhmm_feat;
  }</code></pre><h2>DESCRIPTION</h2>
<p>TMHMM is software for the prediction of transmembrane helices in proteins. See &lt;http://www.cbs.dtu.dk/services/TMHMM/&gt; for more details.</p>
<p>This module parses the &quot;long output&quot; format of TMHMM 2.0 and creates a Bio:SeqFeature::Generic object for each &quot;TMHelix&quot; feature found from lines like this:</p>

<pre>  my_sequence_id  TMHMM2.0  TMhelix     54    76
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Torsten Seemann</h2>
<p>Email torsten.seemann AT infotech.monash.edu.au</p> <h2>CONTRIBUTOR - Bala</h2>
<p>Email savikalpa@fugu-sg.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tools::Tmhmm-&gt;new();
 Function: Builds a new Bio::Tools::Tmhmm object
 Returns : Bio::Tools::Tmhmm
 Args    : Either of the following as per L&lt;Bio::Root::IO&gt; interface
             -fh   =&gt; $filehandle 
             -file =&gt; $filename
</pre> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : my $feat = $Tmhmm-&gt;next_result
 Function: Get the next result set from parser data
 Returns : Bio::SeqFeature::Generic
 Args    : none
</pre>

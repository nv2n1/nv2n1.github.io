---
title: "Bio::Search::Hit::Fasta(3)"
name: "bio-search-hit-fasta"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-hit-fasta/"
description: "Bio::Search::Hit::Fasta – Hit object specific for Fasta-generated hits"
---

<p>Bio::Search::Hit::Fasta – Hit object specific for Fasta-generated hits</p> <h2>SYNOPSIS</h2>
<pre><code>  # You wouldn't normally create these manually; 
  # instead they would be produced by Bio::SearchIO::fasta
  use Bio::Search::Hit::Fasta;
  my $hit = Bio::Search::Hit::Fasta-&gt;new(id=&gt;'LBL_6321', desc=&gt;'lipoprotein', e_val=&gt;0.01);</code></pre><h2>DESCRIPTION</h2>
<p>Bio::Search::Hit::HitI objects are data structures that contain information about specific hits obtained during a library search. Some information will be algorithm-specific, but others will be generally defined, such as the ability to obtain alignment objects corresponding to each hit.</p> <h2>SEE ALSO</h2>
<p>Bio::Search::Hit::HitI, Bio::Search::Hit::GenericHit, Bio::SearchIO::fasta.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably <br/> to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Aaron Mackey</h2>
<p>Email amackey-at-virginia.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>_initialize</h3>
<pre> Function: where the heavy stuff will happen when new is called
</pre> <h3>AUTOLOAD</h3>
<pre> Function: Provide getter/setters for ID,DESC,SIZE,INITN,INIT1,OPT,ZSC,E_VAL
</pre>

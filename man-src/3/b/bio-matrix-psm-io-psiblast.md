---
title: "Bio::Matrix::PSM::IO::psiblast(3)"
name: "bio-matrix-psm-io-psiblast"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-matrix-psm-io-psiblast/"
description: "Bio::Matrix::PSM::IO::psiblast – PSM psiblast parser"
---

<p>Bio::Matrix::PSM::IO::psiblast – PSM psiblast parser</p> <h2>SYNOPSIS</h2>
<pre><code>See Bio::Matrix::PSM::IO for documentation</code></pre><h2>DESCRIPTION</h2>
<p>Parser for ASCII matrices from PSI-BLAST (blastpgp program in BLAST distribution).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - James Thompson</h2>
<p>Email tex@biosysadmin.com</p> <h2>APPENDIX</h2> <h3>new</h3>
<pre> Title   : new
 Usage   : my $psmIO  =  Bio::Matrix::PSM::IO-&gt;new(-format=&gt;'psiblast', 
                                                  -file=&gt;$file);
 Function: Associates a file with the appropriate parser
 Throws  :
 Example :
 Args    :
 Returns : Bio::Matrix::PSM::ProtMatrix-&gt;new(@args);
</pre> <h3>next_psm</h3>
<pre> Title   : next_psm
 Usage   : my $psm = $psmIO-&gt;next_psm();
 Function: Reads the next PSM from the input file, associated with this object
 Throws  : None
 Returns : Bio::Matrix::PSM::ProtPsm object
 Args    : none
</pre>

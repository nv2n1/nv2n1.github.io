---
title: "Bio::AlignIO::psi(3)"
name: "bio-alignio-psi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-alignio-psi/"
description: "Bio::AlignIO::psi – Read/Write PSI-BLAST profile alignment files"
---

<p>Bio::AlignIO::psi – Read/Write PSI-BLAST profile alignment files</p> <h2>SYNOPSIS</h2>
<pre><code>This module will parse PSI-BLAST output of the format seqid XXXX</code></pre><h2>DESCRIPTION</h2>
<p>This is a parser for psi-blast blocks.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason@bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::AlignIO::psi-&gt;new();
 Function: Builds a new Bio::AlignIO::psi object 
 Returns : Bio::AlignIO::psi
 Args    :
</pre> <h3>next_aln</h3>
<pre> Title   : next_aln
 Usage   : $aln = $stream-&gt;next_aln()
 Function: returns the next alignment in the stream
 Returns : Bio::Align::AlignI object
 Args    : NONE
</pre>
<p>See Bio::Align::AlignI</p> <h3>write_aln</h3>
<pre> Title   : write_aln
 Usage   : $stream-&gt;write_aln(@aln)
 Function: writes the NCBI psi-format object (.aln) into the stream
 Returns : 1 for success and 0 for error
 Args    : Bio::Align::AlignI object
</pre>
<p>Bio::Align::AlignI</p>

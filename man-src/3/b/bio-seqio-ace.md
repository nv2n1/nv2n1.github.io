---
title: "Bio::SeqIO::ace(3)"
name: "bio-seqio-ace"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-ace/"
description: "Bio::SeqIO::ace – ace sequence input/output stream"
---

<p>Bio::SeqIO::ace – ace sequence input/output stream</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly. Use it via the Bio::SeqIO class.</p><h2>DESCRIPTION</h2>
<p>This object can transform Bio::Seq objects to and from ace file format. It only parses a DNA or Peptide objects contained in the ace file, producing PrimarySeq objects from them. All other objects in the files will be ignored. It doesn't attempt to parse any annotation attached to the containing Sequence or Protein objects, which would probably be impossible, since everyone's ACeDB schema can be different.</p>
<p>It won't parse ace files containing Timestamps correctly either. This can easily be added if considered necessary.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHORS - James Gilbert</h2>
<p>Email: jgrg@sanger.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_seq</h3>
<pre> Title   : next_seq
 Usage   : $seq = $stream-&gt;next_seq()
 Function: returns the next sequence in the stream
 Returns : Bio::Seq object
 Args    : NONE
</pre> <h3>write_seq</h3>
<pre> Title   : write_seq
 Usage   : $stream-&gt;write_seq(@seq)
 Function: writes the $seq object into the stream
 Returns : 1 for success and 0 for error
 Args    : Bio::Seq object(s)
</pre>

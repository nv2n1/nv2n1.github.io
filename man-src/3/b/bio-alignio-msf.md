---
title: "Bio::AlignIO::msf(3)"
name: "bio-alignio-msf"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-alignio-msf/"
description: "Bio::AlignIO::msf – msf sequence input/output stream"
---

<p>Bio::AlignIO::msf – msf sequence input/output stream</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly. Use it via the Bio::AlignIO class.</p><h2>DESCRIPTION</h2>
<p>This object can transform Bio::Align::AlignI objects to and from msf flat file databases.</p> <h2>FEEDBACK</h2> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHORS - Peter Schattner</h2>
<p>Email: schattner@alum.mit.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_aln</h3>
<pre> Title   : next_aln
 Usage   : $aln = $stream-&gt;next_aln()
 Function: returns the next alignment in the stream. Tries to read *all* MSF
           It reads all non whitespace characters in the alignment
           area. For MSFs with weird gaps (eg ~~~) map them by using
           $aln-&gt;map_chars('~','-')
 Returns : Bio::Align::AlignI object
 Args    : NONE
</pre> <h3>write_aln</h3>
<pre> Title   : write_aln
 Usage   : $stream-&gt;write_aln(@aln)
 Function: writes the $aln object into the stream in MSF format
           Sequence type of the alignment is determined by the first sequence.
 Returns : 1 for success and 0 for error
 Args    : Bio::Align::AlignI object
</pre>

---
title: "Bio::AlignIO::xmfa(3)"
name: "bio-alignio-xmfa"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-alignio-xmfa/"
description: "Bio::AlignIO::xmfa – XMFA MSA Sequence input/output stream"
---

<p>Bio::AlignIO::xmfa – XMFA MSA Sequence input/output stream</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly. Use it via the Bio::AlignIO class.</p><h2>DESCRIPTION</h2>
<p>This object can transform Bio::SimpleAlign objects from XMFA flat file databases. For more information, see:</p>

<pre>  http://asap.ahabs.wisc.edu/mauve-aligner/mauve-user-guide/mauve-output-file-formats.html
</pre>
<p>This module is based on the AlignIO::fasta parser written by Peter Schattner</p> <h2>TODO</h2>
<p>Finish <b>write_aln()</b>, clean up code, allow LargeLocatableSeq (e.g. for very large sequences from Mauve).</p> <h2>FEEDBACK</h2> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHORS</h2>
<p>Chris Fields</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_aln</h3>
<pre> Title   : next_aln
 Usage   : $aln = $stream-&gt;next_aln
 Function: returns the next alignment in the stream.
 Returns : Bio::Align::AlignI object - returns 0 on end of file
            or on error
 Args    : -width =&gt; optional argument to specify the width sequence
           will be written (60 chars by default)
</pre>
<p>See Bio::Align::AlignI</p> <h3>write_aln</h3>
<pre> Title   : write_aln
 Usage   : $stream-&gt;write_aln(@aln)
 Function: writes the $aln object into the stream in xmfa format
 Returns : 1 for success and 0 for error
 Args    : L&lt;Bio::Align::AlignI&gt; object
</pre>
<p>See Bio::Align::AlignI</p> <h3>_get_len</h3>
<pre> Title   : _get_len
 Usage   :
 Function: determine number of alphabetic chars
 Returns : integer
 Args    : sequence string
</pre> <h3>width</h3>
<pre> Title   : width
 Usage   : $obj-&gt;width($newwidth)
           $width = $obj-&gt;width;
 Function: Get/set width of alignment
 Returns : integer value of width
 Args    : on set, new value (a scalar or undef, optional)
</pre>

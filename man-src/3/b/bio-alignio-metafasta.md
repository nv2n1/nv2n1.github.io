---
title: "Bio::AlignIO::metafasta(3)"
name: "bio-alignio-metafasta"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-alignio-metafasta/"
description: "Bio::AlignIO::metafasta – Metafasta MSA Sequence input/output stream"
---

<p>Bio::AlignIO::metafasta – Metafasta MSA Sequence input/output stream</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly. Use it via the Bio::AlignIO class.</p><h2>DESCRIPTION</h2>
<p>This object can transform Bio::SimpleAlign objects to and from metafasta flat file databases.</p>
<p>The format of a metafasta file is</p>

<pre>  &gt;test/1-25
  ABCDEFHIJKLMNOPQRSTUVWXYZ
  &amp;charge
  NBNAANCNJCNNNONNCNNUNNXNZ
  &amp;chemical
  LBSAARCLJCLSMOIMCHHULRXRZ
</pre>
<p>where the sequence block is followed by one or several meta blocks. Each meta block starts with the ampersand character '&amp;' in the first column and is immediately followed by the name of the meta data which continues until the new line. The meta data follows it. All characters, except new line, are important in meta data.</p> <h2>SEE ALSO</h2>
<p>Bio::SeqIO::metafasta</p> <h2>FEEDBACK</h2> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Heikki Lehvaslaiho</h2>
<p>Email heikki-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_aln</h3>
<pre> Title   : next_aln
 Usage   : $aln = $stream-&gt;next_aln()
 Function: returns the next alignment in the stream.
 Returns : L&lt;Bio::Align::AlignI&gt; object - returns 0 on end of file
            or on error
 Args    : NONE
</pre> <h3>write_aln</h3>
<pre> Title   : write_aln
 Usage   : $stream-&gt;write_aln(@aln)
 Function: writes the $aln object into the stream in fasta format
 Returns : 1 for success and 0 for error
 Args    : L&lt;Bio::Align::AlignI&gt; object
</pre> <h3>width</h3>
<pre> Title   : width
 Usage   : $obj-&gt;width($newval)
 Function: Get/Set the line width for METAFASTA output
 Returns : value of width
 Args    : newvalue (optional)
</pre>

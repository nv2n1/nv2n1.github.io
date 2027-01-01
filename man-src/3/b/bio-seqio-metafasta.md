---
title: "Bio::SeqIO::metafasta(3)"
name: "bio-seqio-metafasta"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-metafasta/"
description: "Bio::SeqIO::metafasta – metafasta sequence input/output stream"
---

<p>Bio::SeqIO::metafasta – metafasta sequence input/output stream</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly. Use it via the Bio::SeqIO class.</p><pre><code>  use Bio::SeqIO;
  # read the metafasta file
  $io = Bio::SeqIO-&gt;new(-file =&gt; "test.metafasta",
                        -format =&gt; "metafasta" );
  $seq = $io-&gt;next_seq;</code></pre><h2>DESCRIPTION</h2>
<p>This object can transform Bio::Seq::Meta objects to and from metafasta flat file databases.</p>
<p>For sequence part the code is an exact copy of Bio::SeqIO::fasta module. The only added bits deal with meta data IO.</p>
<p>The format of a metafasta file is</p>

<pre>  &gt;test
  ABCDEFHIJKLMNOPQRSTUVWXYZ
  &amp;charge
  NBNAANCNJCNNNONNCNNUNNXNZ
  &amp;chemical
  LBSAARCLJCLSMOIMCHHULRXRZ
</pre>
<p>where the sequence block is followed by one or several meta blocks. Each meta block starts with the ampersand character '&amp;' in the first column and is immediately followed by the name of the meta data which continues until the new line. The meta data follows it. All characters, except new line, are important in meta data.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Heikki Lehvaslaiho</h2>
<p>Email heikki-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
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
 Args    : array of 1 to n Bio::PrimarySeqI objects
</pre> <h3>width</h3>
<pre> Title   : width
 Usage   : $obj-&gt;width($newval)
 Function: Get/Set the line width for METAFASTA output
 Returns : value of width
 Args    : newvalue (optional)
</pre>

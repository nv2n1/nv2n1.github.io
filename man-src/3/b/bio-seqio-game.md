---
title: "Bio::SeqIO::game(3)"
name: "bio-seqio-game"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-game/"
description: "Bio::SeqIO::game – a class for parsing and writing game-XML"
---

<p>Bio::SeqIO::game -- a class for parsing and writing game-XML</p> <h2>SYNOPSIS</h2>
<p>This module is not used directly, use SeqIO.</p><pre><code> use Bio::SeqIO;
 my $in = Bio::SeqIO-&gt;new ( -file    =&gt; 'file.xml', 
                            -format  =&gt;  'game',
                            -verbose =&gt; 1 );
 my $seq = $in-&gt;next_seq;</code></pre><h2>DESCRIPTION</h2>
<p>Bio::SeqIO::game will parse game XML (version 1.2) or write game XML from a Bio::SeqI implementing object. The XML is readable by the genome annotation editor 'Apollo' (www.gmod.org). It is not backwards compatible with the previous version of game XML. The XML format currently used by Apollo contains a single 'main' annotated sequence, so we will only get a single annotated sequence in the stream when parsing a game-XML record.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists.</p>
<p>Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution.</p>
<p>Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Sheldon McKay</h2>
<p>Email mckays@cshl.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_seq</h3>
<pre> Title   : next_seq
 Usage   : my $seq = $seqio-&gt;next_seq;
 Function: get the main sequence object
 Returns : a Bio::Seq::RichSeq object
 Args    : none
</pre> <h3>write_seq</h3>
<pre> Title   : write_seq
 Usage   : $seqio-&gt;write_seq($seq)
 Function: writes a sequence object as game XML
 Returns : nothing
 Args    : a Bio::SeqI compliant object
</pre> <h3>_getseqs</h3>
<pre> Title   : _getseqs
 Usage   : $self-&gt;_getseqs
 Function: An internal method to invoke the PerlSAX XML handler and get
           the sequence objects
 Returns : an reference to an array with sequence object and annotations
 Args    : none
</pre> <h3>_hide_dna</h3>
<pre> Title   : _hide_dna
 Usage   : $seqio-&gt;_hide_dna
 Function: Hide the DNA for really huge sequences
 Returns : nothing 
 Args    : none
</pre>

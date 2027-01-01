---
title: "Bio::SeqIO::swissdriver(3)"
name: "bio-seqio-swissdriver"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-swissdriver/"
description: "Bio::SeqIO::swissdriver – SwissProt/UniProt handler-based push parser"
---

<p>Bio::SeqIO::swissdriver – SwissProt/UniProt handler-based push parser</p> <h2>SYNOPSIS</h2>
<pre><code>  #It is probably best not to use this object directly, but
  #rather go through the SeqIO handler:
  $stream = Bio::SeqIO-&gt;new(-file =&gt; $filename,
                            -format =&gt; 'swissdriver');
  while ( my $seq = $stream-&gt;next_seq() ) {
      # do something with $seq
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object can transform Bio::Seq objects to and from UniProt flat file databases. The key difference between this parser and the tried-and-true Bio::SeqIO::swiss parser is this version separates the parsing and data manipulation into a 'driver' method (next_seq) and separate object handlers which deal with the data passed to it.</p> <h3>The Driver</h3>
<p>The main purpose of the driver routine, in this case <b>next_seq()</b>, is to carve out the data into meaningful chunks which are passed along to relevant handlers (see below).</p>
<p>Each chunk of data in the has a NAME tag attached to it, similar to that for XML parsing. This designates the type of data passed (annotation type or seqfeature) and the handler to be called for processing the data.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Bioperl Project</h2>
<p>bioperl-l at bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_seq</h3>
<pre> Title   : next_seq
 Usage   : $seq = $stream-&gt;next_seq()
 Function: returns the next sequence in the stream
 Returns : Bio::Seq object
 Args    : none
</pre> <h3>write_seq</h3>
<pre> Title   : write_seq
 Usage   : $stream-&gt;write_seq($seq)
 Function: writes the $seq object (must be seq) to the stream
 Returns : 1 for success and 0 for error
 Args    : array of 1 to n Bio::SeqI objects
</pre> <h3>seqhandler</h3>
<pre> Title   : seqhandler
 Usage   : $stream-&gt;seqhandler($handler)
 Function: Get/Set the Bio::Seq::HandlerBaseI object
 Returns : Bio::Seq::HandlerBaseI 
 Args    : Bio::Seq::HandlerBaseI
</pre>

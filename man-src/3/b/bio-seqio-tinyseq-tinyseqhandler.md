---
title: "Bio::SeqIO::tinyseq::tinyseqHandler(3)"
name: "bio-seqio-tinyseq-tinyseqhandler"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-tinyseq-tinyseqhandler/"
description: "Bio::SeqIO::tinyseq::tinyseqHandler – XML event handlers to support NCBI TinySeq XML parsing"
---

<p>Bio::SeqIO::tinyseq::tinyseqHandler – XML event handlers to support NCBI TinySeq XML parsing</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly; use the SeqIO handler system:</p><pre><code>  $stream = Bio::SeqIO-&gt;new( -file =&gt; $filename, -format =&gt; 'tinyseq' );
  while ( my $seq = $stream-&gt;next_seq ) {
    ....
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object provides event handler methods for parsing sequence files in the NCBI TinySeq XML format. A TinySeq is a lightweight XML file of sequence information on one or more sequences, analgous to FASTA format.</p>
<p>See &lt;https://www.ncbi.nlm.nih.gov/dtd/NCBI_TSeq.mod.dtd&gt; for the DTD.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>SEE ALSO</h2>
<p>Bio::SeqIO, Bio::Seq.</p> <h2>AUTHOR</h2>
<p>Donald Jackson, &lt;donald.jackson@bms.com&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre>  Title         : new
  Usage         : $handler = Bio::SeqIO::tinyseq::tinyseqHandler-&gt;new()
  Function      : instantiates a tinyseqHandler for use by
                  XML::Parser::PerlSAX
  Returns       : Bio::SeqIO::tinyseq::tinyseqHandler object
  Args          : NONE
</pre> <h3>start_document</h3>
<pre>  Title         : start_document
  Usage         : NONE
  Function      : start_document handler for use by XML::Parser::PerlSAX
  Returns       : NONE
  Args          : NONE
</pre> <h3>end_document</h3>
<pre>  Title         : end_document
  Usage         : NONE
  Function      : end_document handler for use by XML::Parser::PerlSAX
  Returns       : NONE
  Args          : NONE
</pre> <h3>start_element</h3>
<pre>  Title         : start_element
  Usage         : NONE
  Function      : start_element handler for use by XML::Parser::PerlSAX
  Returns       : NONE
  Args          : NONE
</pre> <h3>end_element</h3>
<pre>  Title         : end_element
  Usage         : NONE
  Function      : end_element handler for use by XML::Parser::PerlSAX
  Returns       : NONE
  Args          : NONE
</pre> <h3>characters</h3>
<pre>  Title         : characters
  Usage         : NONE
  Function      : characters handler for use by XML::Parser::PerlSAX
  Returns       : NONE
  Args          : NONE
</pre> <h3>TSeq</h3>
<pre>  Title         : TSeq
  Usage         : NONE
  Function      : event handler for END of a TSeq element
  Returns       : loh of parsed sequence atts for Bio::SeqIO::tinyseq
  Args          : NONE
</pre> <h3>_current_element</h3>
<pre>  Title         : _current_element
  Usage         : Internal method
  Function      : Utility method to return current element info
  Returns       : XML::Parser::PerlSAX hash for current element
  Args          : NONE
</pre>

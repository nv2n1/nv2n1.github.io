---
title: "Bio::SeqIO::bsml_sax(3)"
name: "bio-seqio-bsml_sax"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-bsml_sax/"
description: "Bio::SeqIO::bsml_sax – BSML sequence input/output stream using SAX"
---

<p>Bio::SeqIO::bsml_sax – BSML sequence input/output stream using SAX</p> <h2>SYNOPSIS</h2>
<pre><code> It is probably best not to use this object directly, but rather go
 through the SeqIO handler system. To read a BSML file:
    $stream = Bio::SeqIO-&gt;new( -file =&gt; $filename, -format =&gt; 'bsml');
    while ( my $bioSeqObj = $stream-&gt;next_seq() ) {
        # do something with $bioSeqObj
    }
 To write a Seq object to the current file handle in BSML XML format:
    $stream-&gt;write_seq( -seq =&gt; $seqObj);
 If instead you would like a XML::DOM object containing the BSML, use:
    my $newXmlObject = $stream-&gt;to_bsml( -seq =&gt; $seqObj);</code></pre><h2>DEPENDENCIES</h2>
<pre> In addition to parts of the Bio:: hierarchy, this module uses:
 XML::SAX
</pre> <h2>DESCRIPTION</h2>
<pre> This object can transform Bio::Seq objects to and from BSML (XML)
 flatfiles.
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<pre> Report bugs to the Bioperl bug tracking system to help us keep track
 the bugs and their resolution. Bug reports can be submitted via the
 web:
  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason-at-bioperl-dot-org</p> <h2>METHODS</h2> <h3>next_seq</h3>
<pre> Title   : next_seq
 Usage   : my $bioSeqObj = $stream-&gt;next_seq
 Function: Retrieves the next sequence from a SeqIO::bsml stream.
 Returns : A reference to a Bio::Seq::RichSeq object
 Args    :
</pre>

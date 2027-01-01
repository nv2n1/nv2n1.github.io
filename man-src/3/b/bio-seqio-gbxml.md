---
title: "Bio::SeqIO::gbxml(3)"
name: "bio-seqio-gbxml"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-gbxml/"
description: "Bio::SeqIO::gbxml – GenBank sequence input/output stream using SAX"
---

<p>Bio::SeqIO::gbxml – GenBank sequence input/output stream using SAX</p> <h2>SYNOPSIS</h2>
<p>It is probably best not to use this object directly, but rather go through the SeqIO handler system. To read a GenBank XML file:</p><pre><code>   $stream = Bio::SeqIO-&gt;new( -file =&gt; $filename, -format =&gt; 'gbxml');
   while ( my $bioSeqObj = $stream-&gt;next_seq() ) {
        # do something with $bioSeqObj
   }</code></pre><p>To write a Seq object to the current file handle in GenBank XML format:</p><pre><code>   $stream-&gt;write_seq( -seq =&gt; $seqObj);</code></pre><p>If instead you would like a XML::DOM object containing the GBXML, use:</p><pre><code>   my $newXmlObject = $stream-&gt;to_bsml( -seq =&gt; $seqObj);</code></pre><h2>DEPENDENCIES</h2>
<p>In addition to parts of the Bio:: hierarchy, this module uses:</p>
<p>XML::SAX</p> <h2>DESCRIPTION</h2>
<p>This object can transform Bio::Seq objects to and from GenBank XML flatfiles.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre> bioperl-l@bioperl.org                  - General discussion
 http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre> https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ryan Golhar</h2>
<p>Email golharam-at-umdnj-dot-edu</p> <h2>METHODS</h2> <h3>next_seq</h3>
<p>Title : next_seq Usage : my $bioSeqObj = $stream-&gt;next_seq Function: Retrieves the next sequence from a SeqIO::gbxml stream. Returns : A reference to a Bio::Seq::RichSeq object Args :</p>

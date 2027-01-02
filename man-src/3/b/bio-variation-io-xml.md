---
title: "Bio::Variation::IO::xml(3)"
name: "bio-variation-io-xml"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-variation-io-xml/"
description: "Bio::Variation::IO::xml – XML sequence variation input/output stream"
---

<p>Bio::Variation::IO::xml – XML sequence variation input/output stream</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly. Use it via the Bio::Variation::IO class.</p><h2>DESCRIPTION</h2>
<p>This object can transform Bio::Variation::SeqDiff objects to and from XML file databases.</p>
<p>The XML format, although consistent, is still evolving. The current DTD for it is at &lt;http://www.ebi.ac.uk/mutations/DTDE/seqDiff.dtd&gt;.</p> <h2>REQUIREMENTS</h2>
<p>To use this code you need the module XML::Twig which creates an interface to XML::Parser to read XML and modules XML::Writer and IO::String to write XML out.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing lists Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Heikki Lehvaslaiho</h2>
<p>Email: heikki-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next</h3>
<pre> Title   : next
 Usage   : $haplo = $stream-&gt;next()
 Function: returns the next seqDiff in the stream
 Returns : Bio::Variation::SeqDiff object
 Args    : NONE
</pre> <h3>write</h3>
<pre> Title   : write
 Usage   : $stream-&gt;write(@haplos)
 Function: writes the $seqDiff objects into the stream
 Returns : 1 for success and 0 for error
 Args    : Bio::Variation::SeqDiff object
</pre>

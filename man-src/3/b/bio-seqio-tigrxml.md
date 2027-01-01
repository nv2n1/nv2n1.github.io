---
title: "Bio::SeqIO::tigrxml(3)"
name: "bio-seqio-tigrxml"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-tigrxml/"
description: "Bio::SeqIO::tigrxml – Parse TIGR (new) XML"
---

<p>Bio::SeqIO::tigrxml – Parse TIGR (new) XML</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::SeqIO;
  my $in = Bio::SeqIO-&gt;new(-format =&gt; 'tigrcoordset',
                          -file   =&gt; 'file.xml');
  while( my $seq = $in-&gt;next_seq ) {
     # do something...
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a parser for TIGR Coordset XML for their in-progress annotation dbs.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p>

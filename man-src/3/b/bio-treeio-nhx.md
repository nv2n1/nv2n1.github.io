---
title: "Bio::TreeIO::nhx(3)"
name: "bio-treeio-nhx"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-treeio-nhx/"
description: "Bio::TreeIO::nhx – TreeIO implementation for parsing Newick/New Hampshire eXtendend (NHX) format."
---

<p>Bio::TreeIO::nhx – TreeIO implementation for parsing <br/> Newick/New Hampshire eXtendend (NHX) format.</p> <h2>SYNOPSIS</h2>
<pre><code>  # do not use this module directly
  use Bio::TreeIO;
  my $treeio = Bio::TreeIO-&gt;new(-format =&gt; 'nhx', -file =&gt; 'tree.dnd');
  my $tree = $treeio-&gt;next_tree;</code></pre><h2>DESCRIPTION</h2>
<p>This module handles parsing and writing of Newick/New Hampshire eXtended (NHX) format.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted viax the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Aaron Mackey</h2>
<p>Email amackey-at-virginia.edu</p> <h2>CONTRIBUTORS</h2>
<p>Email jason-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p>

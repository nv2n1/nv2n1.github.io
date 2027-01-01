---
title: "Bio::TreeIO::NewickParser(3)"
name: "bio-treeio-newickparser"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-treeio-newickparser/"
description: "Bio::TreeIO::NewickParser – newick string parser"
---

<p>Bio::TreeIO::NewickParser – newick string parser</p> <h2>SYNOPSIS</h2>
<pre><code>  # From newick.pm
  use base qw(Bio::TreeIO Bio::TreeIO::NewickParser);
  # in the next_tree method...
  $self-&gt;parse_newick($_);</code></pre><h2>DESCRIPTION</h2>
<p>This module correctly parses the Newick and NHX formats, sending calls to the BioPerl TreeEventHandler when appropriate in order to build and populate the node objects.</p>
<p>Module which implements a newick string parser as a finite state machine which enables it to parse the full Newick specification.</p>
<p>Taken largely from the Ensembl Compara file with the same name (Bio::EnsEMBL::Compara::Graph::NewickParser), this module adapts the parser to work with BioPerl's event handler-based parsing scheme.</p>
<p>This module is used by nhx.pm and newick.pm, and is NOT called directly. Instead, both of those parsing modules extend this module in order to gain access to the main parsing method.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jessica Severin (EnsEMBL implementation), Greg Jordan (BioPerl adaptation)</h2>

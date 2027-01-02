---
title: "Bio::ClusterIO::unigene(3)"
name: "bio-clusterio-unigene"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-clusterio-unigene/"
description: "Bio::ClusterIO::unigene – UniGene input stream"
---

<p>Bio::ClusterIO::unigene – UniGene input stream</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly. Use it via the Bio::ClusterIO class.</p><h2>DESCRIPTION</h2>
<p>This object reads from Unigene *.data files downloaded from ftp://ftp.ncbi.nih.gov/repository/UniGene/. It does not download and decompress the file, you have to do that yourself.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHORS - Andrew Macgregor</h2>
<p>Email: andrew at cbbc.murdoch.edu.au</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_cluster</h3>
<pre> Title   : next_cluster
 Usage   : $unigene = $stream-&gt;next_cluster()
 Function: returns the next unigene in the stream
 Returns : Bio::Cluster::UniGene object
 Args    : NONE
</pre>

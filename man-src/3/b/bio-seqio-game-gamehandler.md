---
title: "Bio::SeqIO::game::gameHandler(3)"
name: "bio-seqio-game-gamehandler"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-game-gamehandler/"
description: "Bio::SeqIO::game::gameHandler – PerlSAX handler for game-XML"
---

<p>Bio::SeqIO::game::gameHandler -- PerlSAX handler for game-XML</p> <h2>SYNOPSIS</h2>
<pre><code>This modules is not used directly</code></pre><h2>DESCRIPTION</h2>
<p>Bio::SeqIO::game::gameHandler is the top-level XML handler invoked by PerlSAX</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists.</p>
<p>Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Sheldon McKay</h2>
<p>Email mckays@cshl.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>start_document</h3>
<pre> Title   : start_document
 Function: begin parsing the document
</pre> <h3>end_document</h3>
<pre> Title   : end_document
 Function: finish parsing the document
</pre> <h3>load</h3>
<pre> Title   : load
 Usage   : $seqs = $handler-&gt;load
 Function: start parsing
 Returns : a ref to a list of sequence objects
 Args    : an optional flag to suppress &lt;computation_analysis&gt; elements (not used yet)
</pre> <h3>s_game</h3>
<pre> Title   : s_game
 Function: begin parsing game element
</pre> <h3>e_game</h3>
<pre> Title   : e_game
 Function: process the game element
</pre> <h3>e_seq</h3>
<pre> Title   : e_seq
 Function: process the sequence element
</pre> <h3>e_map_position</h3>
<pre> Title   : e_map_position
 Function: process the map_position element
</pre> <h3>e_annotation</h3>
<pre> Title   : e_annotation
 Function: process the annotation
</pre>

---
title: "Bio::Seq::LargeSeqI(3)"
name: "bio-seq-largeseqi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seq-largeseqi/"
description: "Bio::Seq::LargeSeqI – Interface class for sequences that cache their residues in a temporary file"
---

<p>Bio::Seq::LargeSeqI – Interface class for sequences that cache their residues in a temporary file</p> <h2>SYNOPSIS</h2>
<pre><code> #</code></pre><h2>DESCRIPTION</h2>
<p>The interface class defines a group of sequence classes that do not keep their sequence information in memory but store it in a file. This makes it possible to work with very large files even with limited RAM.</p>
<p>The most important consequence of file caching for sequences is that you do not want to inspect the sequence unless absolutely necessary. These sequences typically override the <b>length()</b> method not to check the sequence.</p>
<p>The <b>seq()</b> method is not resettable, if you want to add to the end of the sequence you have to use <b>add_sequence_as_string()</b>, for any other sequence changes you'll have to create a new object.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via email or the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Albert Vilella</h2>
<p>Email avilella-AT-gmail-DOT-com</p> <h2>CONTRIBUTORS</h2>
<p>Heikki Lehvaslaiho, heikki-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>add_sequence_as_string</h3>
<pre> Title   : add_sequence_as_string
 Usage   : $seq-&gt;add_sequence_as_string(&quot;CATGAT&quot;);
 Function: Appends additional residues to an existing  object.
           This allows one to build up a large sequence without
           storing entire object in memory.
 Returns : Current length of sequence
 Args    : string to append
</pre>

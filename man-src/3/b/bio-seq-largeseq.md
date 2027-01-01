---
title: "Bio::Seq::LargeSeq(3)"
name: "bio-seq-largeseq"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seq-largeseq/"
description: "Bio::Seq::LargeSeq – SeqI compliant object that stores sequence as files in /tmp"
---

<p>Bio::Seq::LargeSeq – SeqI compliant object that stores sequence as files in /tmp</p> <h2>SYNOPSIS</h2>
<pre><code>  # normal primary seq usage</code></pre><h2>DESCRIPTION</h2>
<p>This object stores a sequence as a series of files in a temporary directory. The aim is to allow someone the ability to store very large sequences (eg, &gt; 100MBases) in a file system without running out of memory (eg, on a 64 MB real memory machine!).</p>
<p>Of course, to actually make use of this functionality, the programs which use this object <b>must</b> not call $primary_seq-&gt;seq otherwise the entire sequence will come out into memory and probably paste your machine. However, calls $primary_seq-&gt;subseq(10,100) will cause only 90 characters to be brought into real memory.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney</h2>
<p>Email birney@ebi.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>trunc</h3>
<pre> Title   : trunc
 Usage   : $subseq = $myseq-&gt;trunc(10,100);
 Function: Provides a truncation of a sequence,
 Example :
 Returns : a fresh Bio::SeqI object
 Args    :
</pre> <h3>Bio::Seq::LargePrimarySeq methods</h3> <h3>add_sequence_as_string</h3>
<pre> Title   : add_sequence_as_string
 Usage   : $seq-&gt;add_sequence_as_string(&quot;CATGAT&quot;);
 Function: Appends additional residues to an existing LargePrimarySeq object.
           This allows one to build up a large sequence without storing
           entire object in memory.
 Returns : Current length of sequence
 Args    : string to append
</pre>

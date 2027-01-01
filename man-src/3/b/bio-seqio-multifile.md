---
title: "Bio::SeqIO::MultiFile(3)"
name: "bio-seqio-multifile"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-multifile/"
description: "Bio::SeqIO::MultiFile – Treating a set of files as a single input stream"
---

<p>Bio::SeqIO::MultiFile – Treating a set of files as a single input stream</p> <h2>SYNOPSIS</h2>
<pre><code>   my $seqin = Bio::SeqIO::MultiFile-&gt;new( -format =&gt; 'Fasta',
                                           -files  =&gt; ['file1','file2'] );
   while (my $seq = $seqin-&gt;next_seq) {
       # do something with $seq
   }</code></pre><h2>DESCRIPTION</h2>
<p>Bio::SeqIO::MultiFile provides a simple way of bundling a whole set of identically formatted sequence input files as a single stream. File format is automatically determined by &quot;Bio::SeqIO&quot;.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_seq</h3>
<pre> Title   : next_seq
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>next_primary_seq</h3>
<pre> Title   : next_primary_seq
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>_load_file</h3>
<pre> Title   : _load_file
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>_set_file</h3>
<pre> Title   : _set_file
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>_current_seqio</h3>
<pre> Title   : _current_seqio
 Usage   : $obj-&gt;_current_seqio($newval)
 Function:
 Example :
 Returns : value of _current_seqio
 Args    : newvalue (optional)
</pre>

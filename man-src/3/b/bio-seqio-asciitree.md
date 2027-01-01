---
title: "Bio::SeqIO::asciitree(3)"
name: "bio-seqio-asciitree"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-asciitree/"
description: "Bio::SeqIO::asciitree – asciitree sequence input/output stream"
---

<p>Bio::SeqIO::asciitree – asciitree sequence input/output stream</p> <h2>SYNOPSIS</h2>
<pre><code>  # It is probably best not to use this object directly, but
  # rather go through the SeqIO handler system. Go:
    $instream  = Bio::SeqIO-&gt;new(-file =&gt; $filename,
                                 -format =&gt; 'chadoxml');
    $outstream = Bio::SeqIO-&gt;new(-file =&gt; $filename,
                                 -format =&gt; 'asciitree');
    while ( my $seq = $instream-&gt;next_seq() ) {
            $outstream-&gt;write_seq();
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is a WRITE-ONLY SeqIO module. It writes a Bio::SeqI object containing nested SeqFeature objects in such a way that the SeqFeature containment hierarchy is visible as a tree structure</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Chris Mungall</h2>
<p>Email cjm@fruitfly.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>show_detail</h3>
<pre> Title   : show_detail
 Usage   : $obj-&gt;show_detail($newval)
 Function:
 Example :
 Returns : value of show_detail (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>next_seq</h3>
<pre> Title   : next_seq
 Usage   : $seq = $stream-&gt;next_seq()
 Function: returns the next sequence in the stream
 Returns : Bio::Seq object
 Args    :
</pre> <h3>write_seq</h3>
<pre> Title   : write_seq
 Usage   : $stream-&gt;write_seq($seq)
 Function: writes the $seq object (must be seq) to the stream
 Returns : 1 for success and 0 for error
 Args    : array of 1 to n Bio::SeqI objects
</pre>

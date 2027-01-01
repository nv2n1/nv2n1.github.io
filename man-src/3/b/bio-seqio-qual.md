---
title: "Bio::SeqIO::qual(3)"
name: "bio-seqio-qual"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-qual/"
description: "Bio::SeqIO::qual – .qual file input/output stream"
---

<p>Bio::SeqIO::qual – .qual file input/output stream</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly. Use it via the Bio::SeqIO class (see Bio::SeqIO for details).</p><pre><code>  my $in_qual = Bio::SeqIO-&gt;new(-file    =&gt; $qualfile,
                                -format  =&gt; 'qual',
                                -width   =&gt; $width,
                                -verbose =&gt; $verbose);</code></pre><h2>DESCRIPTION</h2>
<p>This object can transform .qual (similar to fasta) objects to and from Bio::Seq::Quality objects. See Bio::Seq::Quality for details.</p>
<p>Like the fasta module, it can take an argument '-width' to change the number of values per line (defaults to 50).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR Chad Matsalla</h2>
<p>Chad Matsalla bioinformatics@dieselwurks.com</p> <h2>CONTRIBUTORS</h2>
<p>Jason Stajich, jason@bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3><b>next_seq()</b></h3>
<pre> Title   : next_seq()
 Usage   : $scf = $stream-&gt;next_seq()
 Function: returns the next scf sequence in the stream
 Returns : Bio::Seq::PrimaryQual object
 Notes   : Get the next quality sequence from the stream.
</pre> <h3>_next_qual</h3>
<pre> Title   : _next_qual
 Usage   : $seq = $stream-&gt;_next_qual() (but do not do
          that. Use $stream-&gt;next_seq() instead)
 Function: returns the next quality in the stream
 Returns : Bio::Seq::PrimaryQual object
 Args    : NONE
 Notes  : An internal method. Gets the next quality in
                the stream.
</pre> <h3><b>next_primary_qual()</b></h3>
<pre> Title   : next_primary_qual()
 Usage   : $seq = $stream-&gt;next_primary_qual()
 Function: returns the next sequence in the stream
 Returns : Bio::PrimaryQual object
 Args    : NONE
</pre> <h3>width</h3>
<pre> Title   : width
 Usage   : $obj-&gt;width($newval)
 Function: Get/Set the number of values per line  for FASTA-like output
 Returns : value of width
 Args    : newvalue (optional)
</pre> <h3>write_seq</h3>
<pre> Title   : write_seq
 Usage   : $obj-&gt;write_seq( -source =&gt; $source,
                            -header  =&gt; &quot;some information&quot;
                            -oneline =&gt; 0);
 Function: Write out a list of quality values to a fasta-style file.
 Returns : Nothing.
 Args    : Requires a reference to a Bio::Seq::Quality object or a
           PrimaryQual object as the -source. Option 1: information
           for the header. Option 2: whether the quality score should
           be on a single line or not
 Notes   : If no -header is provided, $obj-&gt;id() will be used where
           $obj is a reference to either a Quality object or a
           PrimaryQual object. If $source-&gt;id() fails, &quot;unknown&quot; will
           be the header. If the Quality object has $source-&gt;length()
           of &quot;DIFFERENT&quot; (read the pod, luke), write_seq will use the
           length of the PrimaryQual object within the Quality object.
</pre>

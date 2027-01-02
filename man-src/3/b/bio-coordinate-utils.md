---
title: "Bio::Coordinate::Utils(3)"
name: "bio-coordinate-utils"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-coordinate-utils/"
description: "Bio::Coordinate::Utils – Additional methods to create Bio::Coordinate objects."
---

<p>Bio::Coordinate::Utils – Additional methods to create Bio::Coordinate objects.</p> <h2>VERSION</h2>
<p>version 1.007001</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Coordinate::Utils;
    # get a Bio::Align::AlignI compliant object, $aln, somehow
    # it could be a Bio::SimpleAlign
    $mapper = Bio::Coordinate::Utils-&gt;from_align($aln, 1);
    # Build a set of mappers which will map, for each sequence,
    # that sequence position in the alignment (exon position to alignment
    # position)
    my @mappers = Bio::Coordinate::Utils-&gt;from_seq_to_alignmentpos($aln);</code></pre><h2>DESCRIPTION</h2>
<p>This class is a holder of methods that work on or create Bio::Coordinate::MapperI- compliant objects. . These methods are not part of the Bio::Coordinate::MapperI interface and should in general not be essential to the primary function of sequence objects. If you are thinking of adding essential functions, it might be better to create your own sequence class. See Bio::PrimarySeqI, Bio::PrimarySeq, and Bio::Seq for more.</p> <h2>METHODS</h2> <h3>new</h3>
<p><b>new()</b> inherited from Root</p> <h3>from_align</h3>
<pre> Title   : from_align
 Usage   : $mapper = Bio::Coordinate::Utils-&gt;from_align($aln, 1);
 Function:
           Create a mapper out of an alignment.
           The mapper will return a value only when both ends of
           the input range find a match.
           Note: This implementation works only on pairwise alignments
           and is not yet well tested!
 Returns : A Bio::Coordinate::MapperI
 Args    : Bio::Align::AlignI object
           Id for the reference sequence, optional
</pre> <h3>from_seq_to_alignmentpos</h3>
<pre> Title   : from_seq_to_alignmentpos
 Usage   : $mapper = Bio::Coordinate::Utils-&gt;from_seq_to_alignmentpos($aln, 1);
 Function:
           Create a mapper out of an alignment.
           The mapper will map the position of a sequence into that position
           in the alignment.
           Will work on alignments of &gt;= 2 sequences
 Returns : An array of Bio::Coordinate::MapperI
 Args    : Bio::Align::AlignI object
</pre> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/%%7Bdist%7D
</pre> <h2>AUTHORS</h2>
<p>Heikki Lehvaslaiho &lt;heikki@bioperl.org&gt;</p>
<p>Jason Stajich &lt;jason@bioperl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>This software is copyright (c) by Heikki Lehvaslaiho, and by Jason Stajich.</p>
<p>This software is available under the same terms as the perl 5 programming language system itself.</p>

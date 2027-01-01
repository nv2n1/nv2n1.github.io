---
title: "Bio::Seq::SeqFastaSpeedFactory(3)"
name: "bio-seq-seqfastaspeedfactory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seq-seqfastaspeedfactory/"
description: "Bio::Seq::SeqFastaSpeedFactory – Rapid creation of Bio::Seq objects through a factory"
---

<p>Bio::Seq::SeqFastaSpeedFactory – Rapid creation of Bio::Seq objects through a factory</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Seq::SeqFastaSpeedFactory;
    my $factory = Bio::Seq::SeqFastaSpeedFactory-&gt;new();
    my $seq = $factory-&gt;create( -seq =&gt; 'WYRAVLC',
                                -id  =&gt; 'name'     );</code></pre><h2>DESCRIPTION</h2>
<p>This factory was designed to build Bio::Seq objects as quickly as possible, but is not as generic as Bio::Seq::SeqFactory. It can be used to create sequences from non-rich file formats. The Bio::SeqIO::fasta sequence parser uses this factory.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason@bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Seq::SeqFastaSpeedFactory-&gt;new();
 Function: Builds a new Bio::Seq::SeqFastaSpeedFactory object 
 Returns : Bio::Seq::SeqFastaSpeedFactory
 Args    : None
</pre> <h3>create</h3>
<pre> Title   : create
 Usage   : my $seq = $seqbuilder-&gt;create(-seq =&gt; 'CAGT', -id =&gt; 'name');
 Function: Instantiates a new Bio::Seq object, correctly built but very
           fast, knowing stuff about Bio::PrimarySeq and Bio::Seq
 Returns : A Bio::Seq object
 Args    : Initialization parameters for the sequence object we want:
              -id
              -primary_id
              -display_id
              -desc
              -seq
              -alphabet
</pre>

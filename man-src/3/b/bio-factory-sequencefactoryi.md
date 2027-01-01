---
title: "Bio::Factory::SequenceFactoryI(3)"
name: "bio-factory-sequencefactoryi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-factory-sequencefactoryi/"
description: "Bio::Factory::SequenceFactoryI – This interface allows for generic building of sequences in factories which create sequences (like SeqIO)"
---

<p>Bio::Factory::SequenceFactoryI – This interface allows for generic building of sequences in factories which create sequences (like SeqIO)</p> <h2>SYNOPSIS</h2>
<p># do not use this object directly it is an interface # get a Bio::Factory::SequenceFactoryI object like</p><pre><code>    use Bio::Seq::SeqFactory;
    my $seqbuilder = Bio::Seq::SeqFactory-&gt;new('-type' =&gt; 'Bio::PrimarySeq');
    my $seq = $seqbuilder-&gt;create(-seq =&gt; 'ACTGAT',
                                  -display_id =&gt; 'exampleseq');
    print "seq is a ", ref($seq), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>A generic way to build Sequence objects via a pluggable factory. This reduces the amount of code that looks like</p>

<pre>  if( $type  eq 'Bio::PrimarySeq' ) { ... } 
  elsif( $type eq 'Bio::Seq::RichSeq' ) { ... }
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>create</h3>
<pre> Title   : create
 Usage   : my $seq = $seqbuilder-&gt;create(-seq =&gt; 'CAGT', 
                                         -id =&gt; 'name');
 Function: Instantiates new Bio::PrimarySeqI (or one of its child classes)
           This object allows us to genericize the instantiation of sequence
           objects.
 Returns : Bio::PrimarySeqI
 Args    : initialization parameters specific to the type of sequence
           object we want.  Typically 
           -seq        =&gt; $str,
           -display_id =&gt; $name
</pre>

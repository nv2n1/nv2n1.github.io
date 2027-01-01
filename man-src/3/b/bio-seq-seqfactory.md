---
title: "Bio::Seq::SeqFactory(3)"
name: "bio-seq-seqfactory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seq-seqfactory/"
description: "Bio::Seq::SeqFactory – Instantiation of generic Bio::PrimarySeqI (or derived) objects through a factory"
---

<p>Bio::Seq::SeqFactory – Instantiation of generic Bio::PrimarySeqI (or derived) objects through a factory</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Seq::SeqFactory;
    my $factory = Bio::Seq::SeqFactory-&gt;new();
    my $primaryseq = $factory-&gt;create( -seq =&gt; 'WYRAVLC',
                                       -id  =&gt; 'name'     );
    # Create Bio::Seq instead of Bio::PrimarySeq objects:
    my $factory = Bio::Seq::SeqFactory-&gt;new( -type =&gt; 'Bio::Seq' );</code></pre><h2>DESCRIPTION</h2>
<p>This object will build Bio::PrimarySeqI and Bio::SeqI objects generically.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : my $obj = Bio::Seq::SeqFactory-&gt;new();
 Function: Builds a new Bio::Seq::SeqFactory object 
 Returns : Bio::Seq::SeqFactory
 Args    : -type =&gt; string, name of a PrimarySeqI derived class
                    This is optional. Default=Bio::PrimarySeq.
</pre> <h3>create</h3>
<pre> Title   : create
 Usage   : my $seq = $seqbuilder-&gt;create(-seq =&gt; 'CAGT', -id =&gt; 'name');
 Function: Instantiates new Bio::SeqI (or one of its child classes)
           This object allows us to genericize the instantiation of sequence
           objects.
 Returns : Bio::PrimarySeq object (default)
           The return type is configurable using new(-type =&gt;&quot;...&quot;).
 Args    : initialization parameters specific to the type of sequence
           object we want.  Typically 
           -seq        =&gt; $str,
           -display_id =&gt; $name
</pre> <h3>type</h3>
<pre> Title   : type
 Usage   : $obj-&gt;type($newval)
 Function: 
 Returns : value of type
 Args    : newvalue (optional)
</pre>

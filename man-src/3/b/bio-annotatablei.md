---
title: "Bio::AnnotatableI(3)"
name: "bio-annotatablei"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-annotatablei/"
description: "Bio::AnnotatableI – the base interface an annotatable object must implement"
---

<p>Bio::AnnotatableI – the base interface an annotatable object must implement</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::SeqIO;
    # get an annotatable object somehow: for example, Bio::SeqI objects
    # are annotatable
    my $seqio = Bio::SeqIO-&gt;new(-fh =&gt; \*STDIN, -format =&gt; 'genbank');
    while (my $seq = $seqio-&gt;next_seq()) {
        # $seq is-a Bio::AnnotatableI, hence:
        my $ann_coll = $seq-&gt;annotation();
        # $ann_coll is-a Bio::AnnotationCollectionI, hence:
        my @all_anns = $ann_coll-&gt;get_Annotations();
        # do something with the annotation objects
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is the base interface that all annotatable objects must implement. A good example is Bio::Seq which is an AnnotableI object.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<pre> Hilmar Lapp E&lt;lt&gt;hlapp@gmx.netE&lt;gt&gt;
 Allen Day E&lt;lt&gt;allenday@ucla.eduE&lt;gt&gt;
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>annotation</h3>
<pre> Title   : annotation
 Usage   : $obj-&gt;annotation($newval)
 Function: Get the annotation collection for this annotatable object.
 Example : 
 Returns : a Bio::AnnotationCollectionI implementing object, or undef
 Args    : on set, new value (a Bio::AnnotationCollectionI
           implementing object, optional) (an implementation may not
           support changing the annotation collection)
</pre>
<p>See Bio::AnnotationCollectionI</p>

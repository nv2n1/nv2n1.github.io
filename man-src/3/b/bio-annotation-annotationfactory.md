---
title: "Bio::Annotation::AnnotationFactory(3)"
name: "bio-annotation-annotationfactory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-annotation-annotationfactory/"
description: "Bio::Annotation::AnnotationFactory – Instantiates a new Bio::AnnotationI (or derived class) through a factory"
---

<p>Bio::Annotation::AnnotationFactory – Instantiates a new Bio::AnnotationI (or derived class) through a factory</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Annotation::AnnotationFactory;
    # 
    my $factory = Bio::Annotation::AnnotationFactory-&gt;new(
                    -type =&gt; 'Bio::Annotation::SimpleValue');
    my $ann = $factory-&gt;create_object(-value =&gt; 'peroxisome',
                                      -tagname =&gt; 'cellular component');</code></pre><h2>DESCRIPTION</h2>
<p>This object will build Bio::AnnotationI objects generically.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Hilmar Lapp</h2>
<p>Email hlapp at gmx.net</p> <h2>CONTRIBUTORS</h2>
<p>This is mostly copy-and-paste with subsequent adaptation from Bio::Seq::SeqFactory by Jason Stajich. Most credits should in fact go to him.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Annotation::AnnotationFactory-&gt;new();
 Function: Builds a new Bio::Annotation::AnnotationFactory object 
 Returns : Bio::Annotation::AnnotationFactory
 Args    : -type =&gt; string, name of a L&lt;Bio::AnnotationI&gt; derived class.
</pre>
<p>If type is not set the module guesses it based on arguments passed to method create_object.</p> <h3>create_object</h3>
<pre> Title   : create_object
 Usage   : my $seq = $factory-&gt;create_object(&lt;named parameters&gt;);
 Function: Instantiates new Bio::AnnotationI (or one of its child classes)
           This object allows us to genericize the instantiation of
           cluster objects.
 Returns : L&lt;Bio::AnnotationI&gt; compliant object
           The return type is configurable using new(-type =&gt;&quot;...&quot;).
 Args    : initialization parameters specific to the type of annotation
           object we want.
</pre> <h3>type</h3>
<pre> Title   : type
 Usage   : $obj-&gt;type($newval)
 Function: Get/set the type of L&lt;Bio::AnnotationI&gt; object to be created.
           This may be changed at any time during the lifetime of this
           factory.
 Returns : value of type
 Args    : newvalue (optional)
</pre> <h3>_guess_type</h3>
<pre> Title   : _guess_type
 Usage   :
 Function: Guesses the right type of L&lt;Bio::AnnotationI&gt; implementation
           based on initialization parameters for the prospective
           object.
 Example :
 Returns : the type (a string, the module name)
 Args    : initialization parameters to be passed to the prospective
           cluster object
</pre>

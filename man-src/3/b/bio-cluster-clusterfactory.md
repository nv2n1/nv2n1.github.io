---
title: "Bio::Cluster::ClusterFactory(3)"
name: "bio-cluster-clusterfactory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-cluster-clusterfactory/"
description: "Bio::Cluster::ClusterFactory – Instantiates a new Bio::ClusterI (or derived class) through a factory"
---

<p>Bio::Cluster::ClusterFactory – Instantiates a new Bio::ClusterI (or derived class) through a factory</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Cluster::ClusterFactory;
    # if you don't provide a default type, the factory will try
    # some guesswork based on display_id and namespace
    my $factory = Bio::Cluster::ClusterFactory-&gt;new(-type =&gt; 'Bio::Cluster::UniGene');
    my $clu = $factory-&gt;create_object(-description =&gt; 'NAT',
                                      -display_id  =&gt; 'Hs.2');</code></pre><h2>DESCRIPTION</h2>
<p>This object will build Bio::ClusterI objects generically.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email hlapp at gmx.net</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Cluster::ClusterFactory-&gt;new();
 Function: Builds a new Bio::Cluster::ClusterFactory object
 Returns : Bio::Cluster::ClusterFactory
 Args    : -type =&gt; string, name of a ClusterI derived class.
                    If not provided, the factory will have to guess
                    from ID and namespace, which may or may not be
                    successful.
</pre> <h3>create_object</h3>
<pre> Title   : create_object
 Usage   : my $seq = $factory-&gt;create_object(&lt;named parameters&gt;);
 Function: Instantiates new Bio::ClusterI (or one of its child classes)
           This object allows us to genericize the instantiation of
           cluster objects.
 Returns : L&lt;Bio::ClusterI&gt; compliant object
           The return type is configurable using new(-type =&gt;&quot;...&quot;).
 Args    : initialization parameters specific to the type of cluster
           object we want.  Typically
           -display_id  =&gt; $name
           -description =&gt; description of the cluster
           -members     =&gt; arrayref, members of the cluster
</pre> <h3>_guess_type</h3>
<pre> Title   : _guess_type
 Usage   :
 Function: Guesses the right type of L&lt;Bio::ClusterI&gt; implementation
           based on initialization parameters for the prospective
           object.
 Example :
 Returns : the type (a string, the module name)
 Args    : initialization parameters to be passed to the prospective
           cluster object
</pre>

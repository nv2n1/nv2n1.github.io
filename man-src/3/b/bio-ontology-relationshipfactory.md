---
title: "Bio::Ontology::RelationshipFactory(3)"
name: "bio-ontology-relationshipfactory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontology-relationshipfactory/"
description: "Bio::Ontology::RelationshipFactory – Instantiates a new Bio::Ontology::RelationshipI (or derived class) through a factory"
---

<p>Bio::Ontology::RelationshipFactory – Instantiates a new Bio::Ontology::RelationshipI (or derived class) through a factory</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Ontology::RelationshipFactory;
    # the default type is Bio::Ontology::Relationship
    my $factory = Bio::Ontology::RelationshipFactory-&gt;new(
                                 -type =&gt; 'Bio::Ontology::GOterm');
    my $clu = $factory-&gt;create_object(-name =&gt; 'peroxisome',
                                      -ontology =&gt; 'Gene Ontology',
                                      -identifier =&gt; 'GO:0005777');</code></pre><h2>DESCRIPTION</h2>
<p>This object will build Bio::Ontology::RelationshipI objects generically.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : my $obj = Bio::Ontology::RelationshipFactory-&gt;new();
 Function: Builds a new Bio::Ontology::RelationshipFactory object 
 Returns : Bio::Ontology::RelationshipFactory
 Args    : -type =&gt; string, name of a Bio::Ontology::RelationshipI
                    derived class.
                    The default is Bio::Ontology::Relationship.
</pre>
<p>See Bio::Ontology::Relationship, Bio::Ontology::RelationshipI.</p>

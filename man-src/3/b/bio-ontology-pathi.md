---
title: "Bio::Ontology::PathI(3)"
name: "bio-ontology-pathi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontology-pathi/"
description: "Bio::Ontology::PathI – Interface for a path between ontology terms"
---

<p>Bio::Ontology::PathI – Interface for a path between ontology terms</p> <h2>SYNOPSIS</h2>
<pre><code>    # see documentation of methods and an implementation, e.g.,
    # Bio::Ontology::Path</code></pre><h2>DESCRIPTION</h2>
<p>This is the minimal interface for a path between two terms in an ontology. Ontology engines may use this.</p>
<p>Essentially this is a very thin extension of the Bio::Ontology::RelationshipI interface. It basically adds an attribute <b>distance()</b>. For a RelationshipI, you can think of distance as equal to zero (subject == object) or 1 (subject != object).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>distance</h3>
<pre> Title   : distance
 Usage   : $obj-&gt;distance($newval)
 Function: Get (and set if the implementation allows it) the distance
           between the two terms connected by this path.
 Example : 
 Returns : value of distance (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h2>Bio::Ontology::RelationshipI Methods</h2> <h3>subject_term</h3>
<pre> Title   : subject_term
 Usage   : $subj = $rel-&gt;subject_term();
 Function: Set/get for the subject term of this Relationship.
           The common convention for ontologies is to express
           relationships between terms as triples (subject, predicate,
           object).
 Returns : The subject term [Bio::Ontology::TermI].
 Args    :
</pre> <h3>object_term</h3>
<pre> Title   : object_term
 Usage   : $object = $rel-&gt;object_term();
 Function: Set/get for the object term of this Relationship.
           The common convention for ontologies is to express
           relationships between terms as triples (subject, predicate,
           object).
 Returns : The object term [Bio::Ontology::TermI].
 Args    :
</pre> <h3>predicate_term</h3>
<pre> Title   : predicate_term
 Usage   : $type = $rel-&gt;predicate_term();
 Function: Set/get for the predicate of this relationship.
           For a path the predicate (relationship type) is defined as
           the greatest common denominator of all predicates
           (relationship types) encountered along the path. I.e., if
           predicate A is-a predicate B, the greatest common
           denominator for a path containing both predicates A and B is B
 Returns : The predicate term [Bio::Ontology::TermI].
 Args    :
</pre> <h3>ontology</h3>
<pre> Title   : ontology
 Usage   : $ont = $obj-&gt;ontology()
 Function: Get the ontology that defined this relationship.
 Example : 
 Returns : an object implementing Bio::Ontology::OntologyI
 Args    :
</pre>
<p>See Bio::Ontology::OntologyI.</p>

---
title: "Bio::Ontology::Relationship(3)"
name: "bio-ontology-relationship"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontology-relationship/"
description: "Bio::Ontology::Relationship – a relationship for an ontology"
---

<p>Bio::Ontology::Relationship – a relationship for an ontology</p> <h2>SYNOPSIS</h2>
<pre><code>  $rel = Bio::Ontology::Relationship-&gt;new( -identifier     =&gt; "16847",
                                           -subject_term   =&gt; $subj,
                                           -object_term    =&gt; $obj,
                                           -predicate_term =&gt; $pred );</code></pre><h2>DESCRIPTION</h2>
<p>This is a basic implementation of Bio::Ontology::RelationshipI.</p>
<p>The terminology we use here is the one commonly used for ontologies, namely the triple of (subject, predicate, object), which in addition is scoped in a namespace (ontology). It is called triple because it is a tuple of three ontology terms.</p>
<p>There are other terminologies in use for expressing relationships. For those who it helps to better understand the concept, the triple of (child, relationship type, parent) would be equivalent to the terminology chosen here, disregarding the question whether the notion of parent and child is sensible in the context of the relationship type or not. Especially in the case of ontologies with a wide variety of predicates the parent/child terminology and similar ones can quickly become ambiguous (e.g., A synthesises B), meaningless (e.g., A binds B), or even conflicting (e.g., A is-parent-of B), and are therefore strongly discouraged.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing lists Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Christian M. Zmasek</p>
<p>Email: czmasek-at-burnham.org or cmzmasek@yahoo.com</p>
<p>WWW: http://monochrome-effect.net/</p>
<p>Address:</p>

<pre>  Genomics Institute of the Novartis Research Foundation
  10675 John Jay Hopkins Drive
  San Diego, CA 92121
</pre> <h2>CONTRIBUTORS</h2>
<pre> Hilmar Lapp, email: hlapp at gmx.net
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $rel = Bio::Ontology::Relationship-&gt;new(-identifier   =&gt; &quot;16847&quot;,
                                                   -subject_term =&gt; $subject,
                                                   -object_term  =&gt; $object,
                                                   -predicate_term =&gt; $type );
 Function: Creates a new Bio::Ontology::Relationship.
 Returns : A new Bio::Ontology::Relationship object.
 Args    : -identifier     =&gt; the identifier of this relationship [scalar]
           -subject_term   =&gt; the subject term [Bio::Ontology::TermI]
           -object_term    =&gt; the object term [Bio::Ontology::TermI]  
           -predicate_term =&gt; the predicate term [Bio::Ontology::TermI]
</pre> <h3>init</h3>
<pre> Title   : init()
 Usage   : $rel-&gt;init();   
 Function: Initializes this Relationship to all undef.
 Returns : 
 Args    :
</pre> <h3>identifier</h3>
<pre> Title   : identifier
 Usage   : $rel-&gt;identifier( &quot;100050&quot; );
           or
           print $rel-&gt;identifier();
 Function: Set/get for the identifier of this Relationship.
 Returns : The identifier [scalar].
 Args    : The identifier [scalar] (optional).
</pre> <h3>subject_term</h3>
<pre> Title   : subject_term
 Usage   : $rel-&gt;subject_term( $subject );
           or
           $subject = $rel-&gt;subject_term();
 Function: Set/get for the subject term of this Relationship.
           The common convention for ontologies is to express
           relationships between terms as triples (subject, predicate,
           object).
 Returns : The subject term [Bio::Ontology::TermI].
 Args    : The subject term [Bio::Ontology::TermI] (optional).
</pre> <h3>object_term</h3>
<pre> Title   : object_term
 Usage   : $rel-&gt;object_term( $object );
           or
           $object = $rel-&gt;object_term();
 Function: Set/get for the object term of this Relationship.
           The common convention for ontologies is to express
           relationships between terms as triples (subject, predicate,
           object).
 Returns : The object term [Bio::Ontology::TermI].
 Args    : The object term [Bio::Ontology::TermI] (optional).
</pre> <h3>predicate_term</h3>
<pre> Title   : predicate_term
 Usage   : $rel-&gt;predicate_term( $type );
           or
           $type = $rel-&gt;predicate_term();
 Function: Set/get for the predicate (relationship type) of this
           relationship.
           The common convention for ontologies is to express
           relationships between terms as triples (subject, predicate,
           object).
 Returns : The predicate term [Bio::Ontology::TermI].
 Args    : The predicate term [Bio::Ontology::TermI] (optional).
</pre> <h3>ontology</h3>
<pre> Title   : ontology
 Usage   : $ont = $obj-&gt;ontology()
 Function: Get/set the ontology that defined this relationship.
 Example : 
 Returns : an object implementing L&lt;Bio::Ontology::OntologyI&gt;
 Args    : on set, undef or an object implementing 
           Bio::Ontology::OntologyI (optional)
</pre>
<p>See Bio::Ontology::OntologyI.</p> <h3>to_string</h3>
<pre> Title   : to_string()
 Usage   : print $rel-&gt;to_string();
 Function: to_string method for Relationship.
 Returns : A string representation of this Relationship.
 Args    :
</pre> <h2>Deprecated Methods</h2>
<pre>  These methods are deprecated and defined here solely to preserve
  backwards compatibility.
</pre>

---
title: "Bio::Ontology::RelationshipType(3)"
name: "bio-ontology-relationshiptype"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontology-relationshiptype/"
description: "Bio::Ontology::RelationshipType – a relationship type for an ontology"
---

<p>Bio::Ontology::RelationshipType – a relationship type for an ontology</p> <h2>SYNOPSIS</h2>
<pre><code>  #</code></pre><h2>DESCRIPTION</h2>
<p>This class can be used to model various types of relationships (such as &quot;IS_A&quot;, &quot;PART_OF&quot;, &quot;CONTAINS&quot;, &quot;FOUND_IN&quot;, &quot;RELATED_TO&quot;).</p>
<p>This class extends Bio::Ontology::Term, so it essentially is-a Bio::Ontology::TermI. In addition, all methods are overridden such as to make the object immutable.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>get_instance</h3>
<pre> Title   : get_instance
 Usage   : $IS_A       = Bio::Ontology::RelationshipType-&gt;get_instance( &quot;IS_A&quot; );
           $PART_OF    = Bio::Ontology::RelationshipType-&gt;get_instance( &quot;PART_OF&quot; );
           $RELATED_TO = Bio::Ontology::RelationshipType-&gt;get_instance( &quot;RELATED_TO&quot; );
           $CONTAINS   = Bio::Ontology::RelationshipType-&gt;get_instance( &quot;CONTAINS&quot; );
           $FOUND_IN   = Bio::Ontology::RelationshipType-&gt;get_instance( &quot;FOUND_IN&quot; );
 Function: Factory method to create instances of RelationshipType
 Returns : [Bio::Ontology::RelationshipType]
 Args    : &quot;IS_A&quot; or &quot;PART_OF&quot; or &quot;CONTAINS&quot; or &quot;FOUND_IN&quot; or 
           &quot;RELATED_TO&quot; [scalar]
           the ontology [Bio::Ontology::OntologyI] (optional)
</pre> <h3>init</h3>
<pre> Title   : init()
 Usage   : $type-&gt;init();
 Function: Initializes this to all undef and empty lists.
 Returns :
 Args    :
</pre> <h3>equals</h3>
<pre> Title   : equals
 Usage   : if ( $type-&gt;equals( $other_type ) ) { ...
 Function: Compares this type to another one, based on string &quot;eq&quot; of
           the &quot;identifier&quot; field, if at least one of the two types has
           the identifier set, or string eq of the name otherwise.
 Returns : true or false
 Args    : [Bio::Ontology::RelationshipType]
</pre> <h3>identifier</h3>
<pre> Title   : identifier
 Usage   : $term-&gt;identifier( &quot;IS_A&quot; );
           or
           print $term-&gt;identifier();
 Function: Set/get for the immutable identifier of this Type.
 Returns : The identifier [scalar].
 Args    : The identifier [scalar] (optional).
</pre> <h3>name</h3>
<pre> Title   : name
 Usage   : $term-&gt;name( &quot;is a type&quot; );
           or
           print $term-&gt;name();
 Function: Set/get for the immutable name of this Type.
 Returns : The name [scalar].
 Args    : The name [scalar] (optional).
</pre> <h3>definition</h3>
<pre> Title   : definition
 Usage   : $term-&gt;definition( &quot;&quot; );
           or
           print $term-&gt;definition();
 Function: Set/get for the immutable definition of this Type.
 Returns : The definition [scalar].
 Args    : The definition [scalar] (optional).
</pre> <h3>ontology</h3>
<pre> Title   : ontology
 Usage   : $term-&gt;ontology( $top );
           or
           $top = $term-&gt;ontology();
 Function: Set/get for the ontology this relationship type lives in.
 Returns : The ontology [Bio::Ontology::OntologyI].
 Args    : On set, the ontology [Bio::Ontology::OntologyI] (optional).
</pre> <h3>version</h3>
<pre> Title   : version
 Usage   : $term-&gt;version( &quot;1.00&quot; );
           or
           print $term-&gt;version();
 Function: Set/get for immutable version information.
 Returns : The version [scalar].
 Args    : The version [scalar] (optional).
</pre> <h3>is_obsolete</h3>
<pre> Title   : is_obsolete
 Usage   : $term-&gt;is_obsolete( 1 );
           or
           if ( $term-&gt;is_obsolete() )
 Function: Set/get for the immutable obsoleteness of this Type.
 Returns : the obsoleteness [0 or 1].
 Args    : the obsoleteness [0 or 1] (optional).
</pre> <h3>comment</h3>
<pre> Title   : comment
 Usage   : $term-&gt;comment( &quot;...&quot; );
           or
           print $term-&gt;comment();
 Function: Set/get for an arbitrary immutable comment about this Type.
 Returns : A comment.
 Args    : A comment (optional).
</pre> <h2>Private methods</h2>
<p>May be overridden in a derived class, but should never be called from outside.</p> <h3>veto_change</h3>
<pre> Title   : veto_change
 Usage   :
 Function: Called if an attribute is changed. Setting an attribute is
           considered a change if it had a value before and the attempt
           to set it would change the value.
           This method returns the message to be printed in the exception.
 Example :
 Returns : A string
 Args    : The name of the attribute that was attempted to change.
           Optionally, the old value and the new value for reporting
           purposes only.
</pre>

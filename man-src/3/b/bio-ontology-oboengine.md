---
title: "Bio::Ontology::OBOEngine(3)"
name: "bio-ontology-oboengine"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontology-oboengine/"
description: "Bio::Ontology::OBOEngine – An Ontology Engine for OBO style flat file format from the Gene Ontology Consortium"
---

<p>Bio::Ontology::OBOEngine – An Ontology Engine for OBO style flat file format from the Gene Ontology Consortium</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Ontology::OBOEngine;
  my $parser = Bio::Ontology::OBOEngine-&gt;new
        ( -file =&gt; "gene_ontology.obo" );
  my $engine = $parser-&gt;parse();</code></pre><h2>DESCRIPTION</h2>
<p>Needs Graph.pm from CPAN.</p>
<p>This module replaces SimpleGOEngine.pm, which is deprecated.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Sohel Merchant</p>
<p>Email: s-merchant@northwestern.edu</p>
<p>Address:</p>

<pre>  Northwestern University
  Center for Genetic Medicine (CGM), dictyBase
  Suite 1206,
  676 St. Clair st
  Chicago IL 60611
</pre> <h3>CONTRIBUTOR</h3>
<pre> Hilmar Lapp, hlapp at gmx.net
 Chris Mungall,   cjm at fruitfly.org
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $engine = Bio::Ontology::OBOEngine-&gt;new()
 Function: Creates a new OBOEngine
 Returns : A new OBOEngine object
 Args    :
</pre> <h3>init</h3>
<pre> Title   : init()
 Usage   : $engine-&gt;init();
 Function: Initializes this Engine.
 Returns :
 Args    :
</pre> <h3>is_a_relationship</h3>
<pre> Title   : is_a_relationship()
 Usage   : $IS_A = $engine-&gt;is_a_relationship();
 Function: Returns a Bio::Ontology::RelationshipType object for &quot;is-a&quot;
           relationships
 Returns : Bio::Ontology::RelationshipType set to &quot;IS_A&quot;
 Args    :
</pre> <h3>part_of_relationship</h3>
<pre> Title   : part_of_relationship()
 Usage   : $PART_OF = $engine-&gt;part_of_relationship();
 Function: Returns a Bio::Ontology::RelationshipType object for &quot;part-of&quot;
           relationships
 Returns : Bio::Ontology::RelationshipType set to &quot;PART_OF&quot;
 Args    :
</pre> <h3>related_to_relationship</h3>
<pre> Title   : related_to_relationship()
 Usage   : $RELATED_TO = $engine-&gt;related_to_relationship();
 Function: Returns a Bio::Ontology::RelationshipType object for &quot;related-to&quot;
           relationships
 Returns : Bio::Ontology::RelationshipType set to &quot;RELATED_TO&quot;
 Args    :
</pre> <h3>regulates_relationship</h3>
<pre> Title   : regulates_relationship()
 Usage   : $REGULATES = $engine-&gt;regulates_relationship();
 Function: Returns a Bio::Ontology::RelationshipType object for &quot;regulates&quot;
           relationships
 Returns : Bio::Ontology::RelationshipType set to &quot;REGULATES&quot;
 Args    :
</pre> <h3>positively_regulates_relationship</h3>
<pre> Title   : positively_regulates_relationship()
 Usage   : $REGULATES = $engine-&gt;positively_regulates_relationship();
 Function: Returns a Bio::Ontology::RelationshipType object for &quot;positively_regulates&quot;
           relationships
 Returns : Bio::Ontology::RelationshipType set to &quot;POSITIVELY_REGULATES&quot;
 Args    :
</pre> <h3>negatively_regulates_relationship</h3>
<pre> Title   : negatively_regulates_relationship()
 Usage   : $REGULATES = $engine-&gt;negatively_regulates_relationship();
 Function: Returns a Bio::Ontology::RelationshipType object for &quot;negatively_regulates&quot;
           relationships
 Returns : Bio::Ontology::RelationshipType set to &quot;POSITIVELY_REGULATES&quot;
 Args    :
</pre> <h3>add_term</h3>
<pre> Title   : add_term
 Usage   : $engine-&gt;add_term( $term_obj );
 Function: Adds a Bio::Ontology::TermI to this engine
 Returns : true if the term was added and false otherwise (e.g., if the
           term already existed in the ontology engine)
 Args    : Bio::Ontology::TermI`
</pre> <h3>has_term</h3>
<pre> Title   : has_term
 Usage   : $engine-&gt;has_term( $term );
 Function: Checks whether this engine contains a particular term
 Returns : true or false
 Args    : Bio::Ontology::TermI
           or
           Term identifier (e.g. &quot;GO:0012345&quot;)
</pre> <h3>add_relationship_type</h3>
<pre> Title   : add_relationship_type
 Usage   : $engine-&gt;add_relationship_type( $type_name, $ont );
 Function: Adds a new relationship type to the engine.  Use
           get_relationship_type($type_name) to retrieve.
 Returns : true if successfully added, false otherwise
 Args    : relationship type name to add (scalar)
           ontology to which to assign the relationship type
</pre> <h3>get_relationship_type</h3>
<pre> Title   : get_relationship_type
 Usage   : $engine-&gt;get_relationship_type( $type_name );
 Function: Gets a Bio::Ontology::RelationshipI object corresponding
           to $type_name
 Returns : a Bio::Ontology::RelationshipI object
 Args    :
</pre> <h3>add_relationship</h3>
<pre> Title   : add_relationship
 Usage   : $engine-&gt;add_relationship( $relationship );
           $engine-&gt;add_relatioship( $subject_term, $predicate_term,
                                     $object_term, $ontology );
           $engine-&gt;add_relatioship( $subject_id, $predicate_id,
                                     $object_id, $ontology);
 Function: Adds a relationship to this engine
 Returns : true if successfully added, false otherwise
 Args    : The relationship in one of three ways:
             a) subject (or child) term id, Bio::Ontology::TermI
                (rel.type), object (or parent) term id, ontology
           or
             b) subject Bio::Ontology::TermI, predicate
                Bio::Ontology::TermI (rel.type), object
                Bio::Ontology::TermI, ontology
           or
             c) Bio::Ontology::RelationshipI-compliant object
</pre> <h3>get_relationships</h3>
<pre> Title   : get_relationships
 Usage   : $engine-&gt;get_relationships( $term );
 Function: Returns all relationships of a term, or all relationships in
           the graph if no term is specified.
 Returns : Relationship
 Args    : term id
           or
           Bio::Ontology::TermI
</pre> <h3>get_all_relationships</h3>
<pre> Title   : get_all_relationships
 Usage   : @rels = $engine-&gt;get_all_relationships();
 Function: Returns all relationships in the graph.
 Returns : Relationship
 Args    :
</pre> <h3>get_predicate_terms</h3>
<pre> Title   : get_predicate_terms
 Usage   : $engine-&gt;get_predicate_terms();
 Function: Returns the types of relationships this engine contains
 Returns : Bio::Ontology::RelationshipType
 Args    :
</pre> <h3>get_child_terms</h3>
<pre> Title   : get_child_terms
 Usage   : $engine-&gt;get_child_terms( $term_obj, @rel_types );
           $engine-&gt;get_child_terms( $term_id, @rel_types );
 Function: Returns the children of this term
 Returns : Bio::Ontology::TermI
 Args    : Bio::Ontology::TermI, Bio::Ontology::RelationshipType
           or
           term id, Bio::Ontology::RelationshipType
           if NO Bio::Ontology::RelationshipType is indicated: children
           of ALL types are returned
</pre> <h3>get_descendant_terms</h3>
<pre> Title   : get_descendant_terms
 Usage   : $engine-&gt;get_descendant_terms( $term_obj, @rel_types );
           $engine-&gt;get_descendant_terms( $term_id, @rel_types );
 Function: Returns the descendants of this term
 Returns : Bio::Ontology::TermI
 Args    : Bio::Ontology::TermI, Bio::Ontology::RelationshipType
           or
           term id, Bio::Ontology::RelationshipType
           if NO Bio::Ontology::RelationshipType is indicated:
           descendants of ALL types are returned
</pre> <h3>get_parent_terms</h3>
<pre> Title   : get_parent_terms
 Usage   : $engine-&gt;get_parent_terms( $term_obj, @rel_types );
           $engine-&gt;get_parent_terms( $term_id, @rel_types );
 Function: Returns the parents of this term
 Returns : Bio::Ontology::TermI
 Args    : Bio::Ontology::TermI, Bio::Ontology::RelationshipType
           or
           term id, Bio::Ontology::RelationshipType
           if NO Bio::Ontology::RelationshipType is indicated:
           parents of ALL types are returned
</pre> <h3>get_ancestor_terms</h3>
<pre> Title   : get_ancestor_terms
 Usage   : $engine-&gt;get_ancestor_terms( $term_obj, @rel_types );
           $engine-&gt;get_ancestor_terms( $term_id, @rel_types );
 Function: Returns the ancestors of this term
 Returns : Bio::Ontology::TermI
 Args    : Bio::Ontology::TermI, Bio::Ontology::RelationshipType
           or
           term id, Bio::Ontology::RelationshipType
           if NO Bio::Ontology::RelationshipType is indicated:
           ancestors of ALL types are returned
</pre> <h3>get_leaf_terms</h3>
<pre> Title   : get_leaf_terms
 Usage   : $engine-&gt;get_leaf_terms();
 Function: Returns the leaf terms
 Returns : Bio::Ontology::TermI
 Args    :
</pre> <h3><b>get_root_terms()</b></h3>
<pre> Title   : get_root_terms
 Usage   : $engine-&gt;get_root_terms();
 Function: Returns the root terms
 Returns : Bio::Ontology::TermI
 Args    :
</pre> <h3>get_terms</h3>
<pre> Title   : get_terms
 Usage   : @terms = $engine-&gt;get_terms( &quot;GO:1234567&quot;, &quot;GO:2234567&quot; );
 Function: Returns term objects with given identifiers
 Returns : Bio::Ontology::TermI, or the term corresponding to the
           first identifier if called in scalar context
 Args    : term ids
</pre> <h3>get_all_terms</h3>
<pre> Title   : get_all_terms
 Usage   : $engine-&gt;get_all_terms();
 Function: Returns all terms in this engine
 Returns : Bio::Ontology::TermI
 Args    :
</pre> <h3>find_terms</h3>
<pre> Title   : find_terms
 Usage   : ($term) = $oe-&gt;find_terms(-identifier =&gt; &quot;SO:0000263&quot;);
 Function: Find term instances matching queries for their attributes.
           This implementation can efficiently resolve queries by
           identifier.
 Example :
 Returns : an array of zero or more Bio::Ontology::TermI objects
 Args    : Named parameters. The following parameters should be recognized
           by any implementations:
              -identifier    query by the given identifier
              -name          query by the given name
</pre> <h3>find_identically_named_terms</h3>
<pre> Title   : find_identically_named_terms
 Usage   : ($term) = $oe-&gt;find_identically_named_terms($term0);
 Function: Find term instances where names match the query term
           name exactly
 Example :
 Returns : an array of zero or more Bio::Ontology::TermI objects
 Args    : a Bio::Ontology::TermI object
</pre> <h3>find_identical_terms</h3>
<pre> Title   : find_identical_terms
 Usage   : ($term) = $oe-&gt;find_identical_terms($term0);
 Function: Find term instances where name or synonym
           matches the query exactly
 Example :
 Returns : an array of zero or more Bio::Ontology::TermI objects
 Args    : a Bio::Ontology::TermI object
</pre> <h3>find_similar_terms</h3>
<pre> Title   : find_similar_terms
 Usage   : ($term) = $oe-&gt;find_similar_terms($term0);
 Function: Find term instances where name or synonym, or part of one,
           matches the query.
 Example :
 Returns : an array of zero or more Bio::Ontology::TermI objects
 Args    : a Bio::Ontology::TermI object
</pre> <h3>relationship_factory</h3>
<pre> Title   : relationship_factory
 Usage   : $fact = $obj-&gt;relationship_factory()
 Function: Get/set the object factory to be used when relationship
           objects are created by the implementation on-the-fly.
 Example :
 Returns : value of relationship_factory (a Bio::Factory::ObjectFactoryI
           compliant object)
 Args    : on set, a Bio::Factory::ObjectFactoryI compliant object
</pre> <h3>term_factory</h3>
<pre> Title   : term_factory
 Usage   : $fact = $obj-&gt;term_factory()
 Function: Get/set the object factory to be used when term objects are
           created by the implementation on-the-fly.
           Note that this ontology engine implementation does not
           create term objects on the fly, and therefore setting this
           attribute is meaningless.
 Example :
 Returns : value of term_factory (a Bio::Factory::ObjectFactoryI
           compliant object)
 Args    : on set, a Bio::Factory::ObjectFactoryI compliant object
</pre> <h3>graph</h3>
<pre> Title   : graph()
 Usage   : $engine-&gt;graph();
 Function: Returns the Graph this engine is based on
 Returns : Graph
 Args    :
</pre>

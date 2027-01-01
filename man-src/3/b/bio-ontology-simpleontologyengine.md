---
title: "Bio::Ontology::SimpleOntologyEngine(3)"
name: "bio-ontology-simpleontologyengine"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontology-simpleontologyengine/"
description: "Bio::Ontology::SimpleOntologyEngine – Implementation of OntologyEngineI interface"
---

<p>Bio::Ontology::SimpleOntologyEngine – Implementation of OntologyEngineI interface</p> <h2>SYNOPSIS</h2>
<pre><code>  my $soe = Bio::Ontology::SimpleOntologyEngine-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>This is a &quot;simple&quot; implementation of Bio::Ontology::OntologyEngineI.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Peter Dimitrov</h2>
<p>Email dimitrov@gnf.org</p> <h2>CONTRIBUTORS</h2>
<p>Hilmar Lapp, hlapp at gmx.net</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $soe = Bio::Ontology::SimpleOntologyEngine-&gt;new;
 Function: Initializes the ontology engine.
 Example : $soe = Bio::Ontology::SimpleOntologyEngine-&gt;new;
 Returns : Object of class SimpleOntologyEngine.
 Args    :
</pre> <h3>_instantiated_terms_store</h3>
<pre> Title   : _instantiated_terms_store
 Usage   : $obj-&gt;_instantiated_terms_store($newval)
 Function:
 Example :
 Returns : hash
 Args    : empty hash
</pre> <h3>mark_instantiated</h3>
<pre> Title   : mark_instantiated
 Usage   : $self-&gt;mark_instantiated(TermI terms): TermI
 Function: Marks TermI objects as fully instantiated,
           allowing for proper counting of the number of terms in the term store.
           The TermI objects has to be already stored in the term store in order
           to be marked.
 Example : $self-&gt;mark_instantiated($term);
 Returns : its argument or throws an exception if a term is not
           in the term store.
 Args    : array of objects of class TermI.
</pre> <h3>mark_uninstantiated</h3>
<pre> Title   : mark_uninstantiated
 Usage   : $self-&gt;mark_uninstantiated(TermI terms): TermI
 Function: Marks TermI objects as not fully instantiated,
 Example : $self-&gt;mark_uninstantiated($term);
 Returns : its argument or throws an exception if a term is not
           in the term store(if the term is not marked it does nothing).
 Args    : array of objects of class TermI.
</pre> <h3>_term_store</h3>
<pre> Title   : term_store
 Usage   : $obj-&gt;_term_store($newval)
 Function:
 Example :
 Returns : reference to an array of Bio::Ontology::TermI objects
 Args    : reference to an array of Bio::Ontology::TermI objects
</pre> <h3>add_term</h3>
<pre> Title   : add_term
 Usage   : add_term(TermI term): TermI
 Function: Adds TermI object to the ontology engine term store.
 Marks the term fully instantiated by default.
 Example : $soe-&gt;add_term($term)
 Returns : its argument.
 Args    : object of class TermI.
</pre> <h3>get_term_by_identifier</h3>
<pre> Title   : get_term_by_identifier
 Usage   : get_term_by_identifier(String id): TermI
 Function: Retrieves terms from the term store by their identifier
           field, or an empty list if not there.
 Example : $term = $soe-&gt;get_term_by_identifier(&quot;IPR000001&quot;);
 Returns : An array of zero or more Bio::Ontology::TermI objects.
 Args    : An array of identifier strings
</pre> <h3>_get_number_rels</h3>
<pre> Title   : get_number_rels
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>_get_number_terms</h3>
<pre> Title   : _get_number_terms
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>_relationship_store</h3>
<pre> Title   : _storerelationship_store
 Usage   : $obj-&gt;relationship_store($newval)
 Function:
 Example :
 Returns : reference to an array of Bio::Ontology::TermI objects
 Args    : reference to an array of Bio::Ontology::TermI objects
</pre> <h3>_inverted_relationship_store</h3>
<pre> Title   : _inverted_relationship_store
 Usage   :
 Function:
 Example :
 Returns : reference to an array of Bio::Ontology::TermI objects
 Args    : reference to an array of Bio::Ontology::TermI objects
</pre> <h3>_relationship_type_store</h3>
<pre> Title   : _relationship_type_store
 Usage   : $obj-&gt;_relationship_type_store($newval)
 Function:
 Example :
 Returns : reference to an array of Bio::Ontology::RelationshipType objects
 Args    : reference to an array of Bio::Ontology::RelationshipType objects
</pre> <h3>_add_relationship_simple</h3>
<pre> Title   : _add_relationship_simple
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>add_relationship</h3>
<pre> Title   : add_relationship
 Usage   : add_relationship(RelationshipI relationship): RelationshipI
 Function: Adds a relationship object to the ontology engine.
 Example :
 Returns : Its argument.
 Args    : A RelationshipI object.
</pre> <h3>get_relationships</h3>
<pre> Title   : get_relationships
 Usage   : get_relationships(): RelationshipI
 Function: Retrieves all relationship objects.
 Example :
 Returns : Array of RelationshipI objects
 Args    :
</pre> <h3>get_all_relationships</h3>
<pre> Title   : get_all_relationships
 Usage   : get_all_relationships(): RelationshipI
 Function: Retrieves all relationship objects.
 Example :
 Returns : Array of RelationshipI objects
 Args    :
</pre> <h3>get_predicate_terms</h3>
<pre> Title   : get_predicate_terms
 Usage   : get_predicate_terms(): TermI
 Function: Retrieves all relationship types stored in the engine
 Example :
 Returns : reference to an array of Bio::Ontology::RelationshipType objects
 Args    :
</pre> <h3>_is_rel_type</h3>
<pre> Title   : _is_rel_type
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>_typed_traversal</h3>
<pre> Title   : _typed_traversal
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>get_child_terms</h3>
<pre> Title   : get_child_terms
 Usage   : get_child_terms(TermI term, TermI predicate_terms): TermI
           get_child_terms(TermI term, RelationshipType predicate_terms): TermI
 Function: Retrieves all child terms of a given term, that satisfy a
           relationship among those that are specified in the second
           argument or undef otherwise. get_child_terms is a special
           case of get_descendant_terms, limiting the search to the
           direct descendants.
 Example :
 Returns : Array of TermI objects.
 Args    : First argument is the term of interest, second is the list of
           relationship type terms.
</pre> <h3>get_descendant_terms</h3>
<pre> Title   : get_descendant_terms
 Usage   : get_descendant_terms(TermI term, TermI rel_types): TermI
           get_child_terms(TermI term, RelationshipType predicate_terms): TermI
 Function: Retrieves all descendant terms of a given term, that
           satisfy a relationship among those that are specified in
           the second argument or undef otherwise. Uses
           _typed_traversal to find all descendants.
 Example :
 Returns : Array of TermI objects.
 Args    : First argument is the term of interest, second is the list of
           relationship type terms.
</pre> <h3>get_parent_terms</h3>
<pre> Title   : get_parent_terms
 Usage   : get_parent_terms(TermI term, TermI predicate_terms): TermI
           get_child_terms(TermI term, RelationshipType predicate_terms): TermI
 Function: Retrieves all parent terms of a given term, that satisfy a
           relationship among those that are specified in the second
           argument or undef otherwise. get_parent_terms is a special
           case of get_ancestor_terms, limiting the search to the
           direct ancestors.
 Example :
 Returns : Array of TermI objects.
 Args    : First argument is the term of interest, second is the list of relationship type terms.
</pre> <h3>get_ancestor_terms</h3>
<pre> Title   : get_ancestor_terms
 Usage   : get_ancestor_terms(TermI term, TermI predicate_terms): TermI
           get_child_terms(TermI term, RelationshipType predicate_terms): TermI
 Function: Retrieves all ancestor terms of a given term, that satisfy
           a relationship among those that are specified in the second
           argument or undef otherwise. Uses _typed_traversal to find
           all ancestors.
 Example :
 Returns : Array of TermI objects.
 Args    : First argument is the term of interest, second is the list
           of relationship type terms.
</pre> <h3>get_leaf_terms</h3>
<pre> Title   : get_leaf_terms
 Usage   : get_leaf_terms(): TermI
 Function: Retrieves all leaf terms from the ontology. Leaf term is a term w/o descendants.
 Example : @leaf_terms = $obj-&gt;get_leaf_terms()
 Returns : Array of TermI objects.
 Args    :
</pre> <h3>get_root_terms</h3>
<pre> Title   : get_root_terms
 Usage   : get_root_terms(): TermI
 Function: Retrieves all root terms from the ontology. Root term is a term w/o descendants.
 Example : @root_terms = $obj-&gt;get_root_terms()
 Returns : Array of TermI objects.
 Args    :
</pre> <h3>_filter_repeated</h3>
<pre> Title   : _filter_repeated
 Usage   : @lst = $self-&gt;_filter_repeated(@old_lst);
 Function: Removes repeated terms
 Example :
 Returns : List of unique TermI objects
 Args    : List of TermI objects
</pre> <h3>get_all_terms</h3>
<pre> Title   : get_all_terms
 Usage   : get_all_terms(): TermI
 Function: Retrieves all terms currently stored in the ontology.
 Example : @all_terms = $obj-&gt;get_all_terms()
 Returns : Array of TermI objects.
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
</pre> <h3>_filter_unmarked</h3>
<pre> Title   : _filter_unmarked
 Usage   : _filter_unmarked(TermI terms): TermI
 Function: Removes the uninstantiated terms from the list of terms
 Example :
 Returns : array of fully instantiated TermI objects
 Args    : array of TermI objects
</pre> <h3>remove_term_by_id</h3>
<pre> Title   : remove_term_by_id
 Usage   : remove_term_by_id(String id): TermI
 Function: Removes TermI object from the ontology engine using the
           string id as an identifier. Current implementation does not
           enforce consistency of the relationships using that term.
 Example : $term = $soe-&gt;remove_term_by_id($id);
 Returns : Object of class TermI or undef if not found.
 Args    : The string identifier of a term.
</pre> <h3>to_string</h3>
<pre> Title   : to_string
 Usage   : print $sv-&gt;to_string();
 Function: Currently returns formatted string containing the number of
           terms and number of relationships from the ontology engine.
 Example : print $sv-&gt;to_string();
 Returns :
 Args    :
</pre> <h3>_unique_termid</h3>
<pre> Title   : _unique_termid
 Usage   :
 Function: Returns a string that can be used as ID using fail-over
           approaches.
           If the identifier attribute is not set, it uses the
           combination of name and ontology name, provided both are
           set. If they are not, it returns the name alone.
           Note that this is a private method. Call from inheriting
           classes but not from outside.
 Example :
 Returns : a string
 Args    : a Bio::Ontology::TermI compliant object
</pre>

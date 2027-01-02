---
title: "GO::Model::Graph(3)"
name: "go-model-graph"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-model-graph/"
description: "GO::Model::Graph – a collection of relationships over terms"
---

<p>GO::Model::Graph – a collection of relationships over terms</p> <h2>SYNOPSIS</h2>
<pre><code>  # FETCHING GRAPH FROM FILES
  use GO::Parser;
  my $parser = new GO::Parser({handler=&gt;'obj'});
  $parser-&gt;parse("gene_ontology.obo");     # ontology
  $parser-&gt;parse("gene-associations.sgd"); # gene assocs
  # get L&lt;GO::Model::Graph&gt; object
  my $graph = $parser-&gt;handler-&gt;graph;
  my $terms = $graph-&gt;term_query("/transmembrane/");  # matching terms
  foreach my $term (@$terms) {
    # find gene products associated to this term
    my $assocs = $graph-&gt;deep_association_list($term-&gt;acc);
    printf "Term: %s %s\n", $term-&gt;acc, $term-&gt;name;
    print "  Associations (direct and via transitive closure_\n";
    foreach my $assoc (@$assocs) {
      next if $assoc-&gt;is_not;
      printf "  Assoc evidence: %s to: %s %s\n",
        join(';', map {$_-&gt;code} @{$assoc-&gt;evidence_list}),
        $assoc-&gt;gene_product-&gt;xref-&gt;as_str,
        $assoc-&gt;gene_product-&gt;symbol;
    }
  }
  # -- alternatively, use this code... --
  # FETCHING FROM DATABASE (requires go-db-perl library)
  # pretty-printing a subgraph from "nuclear pore"
  $apph = GO::AppHandle-&gt;connect(-dbname=&gt;"$dbname");
  $term = $apph-&gt;get_term({name=&gt;"nuclear pore"});
  $graph =
          $apph-&gt;get_graph_by_terms([$term], $depth);
  $it = $graph-&gt;create_iterator;
  # returns a GO::Model::GraphIterator object
  while (my $ni = $it-&gt;next_node_instance) {
    $depth = $ni-&gt;depth;
    $term = $ni-&gt;term;
    $reltype = $ni-&gt;parent_rel-&gt;type;
    printf 
      "%s %8s Term = %s (%s)  // number_of_association=%s // depth=%d\n",
          "----" x $depth,
          $reltype,
          $term-&gt;name,
          $term-&gt;public_acc,
          $term-&gt;n_associations || 0,
          $depth;
  }</code></pre><h2>DESCRIPTION</h2>
<p>Object containing Nodes (GO::Model::Term objects) and relationships (:&lt;GO::Model::Relationship&gt; objects)</p>
<p>this may be either the whole ontology tree, or a subgraph, depending on how the object is instantiated.</p> <h3>ONTOLOGY GRAPH MODEL</h3>
<p>relationships can be thought of as <b>statements</b> or sentences of the form</p>

<pre>  SUBJECT-TERM PREDICATE OBJECT-TERM
</pre>
<p>for example,</p>

<pre>  &quot;dog&quot; IS_A &quot;animal&quot;
  &quot;G-Protein coupled receptor&quot; IS_A &quot;transmembrane receptor&quot;
</pre>
<p>Statements have a <b>subject</b> (i.e. the subject of the sentence/statement), a predicate/relationship-type and an <b>object</b> (i.e. the object of the sentence/statement)</p>
<p>Relationships can also be seen as arcs in a directed graph, with the subject being equivalent to the child, and the object equivalent to the parent. The arc is labeled with the predicate/relationship-type.</p>
<p>perl doesn't handle bidirectional links between objects too well, so rather than having the relationship object know about the terms or the term know about the realtionships, all the graph info is in the Graph object</p>
<p>the Relationship object gives you the accessions of the related terms, use the Graph methods to fetch these actual terms.</p>
<p>The idea is to keep the Term &amp; Relationship objects lightweight, and keep the Graph logic in the Graph object. The Graph object is responsible for stuff like making sure that a Term object is not instantiated twice if it can be reached by two different paths.</p>
<p>Currently all graphs are acyclic, cyclic graphs may be allowed in the future when such relationships are added to GO/OBOA</p> <h3>TRANSITIVE CLOSURES</h3>
<pre> graph object will calculate transitive closures for you - that is it
will follow the path in the graph to the root or to all leafs
</pre> <h3>ITERATORS</h3>
<p>Using the create_iterator and iterate methods, you can create &quot;visitors&quot; that will traverse the graph, performing actions along the way. Functional-style programming is encouraged, as the <b>iterature()</b> method allows for the passing of lexical closures:</p>

<pre>  $graph-&gt;iterate(sub {$term=shift-&gt;term;
                       printf &quot;%s %s\n&quot;, $term-&gt;acc,$term-&gt;name},
                  {direction=&gt;'up',
                   acc=&gt;&quot;GO:0008045&quot;})
</pre> <h3>SEE ALSO</h3>
<p>go-perl GO::Model::Term GO::Parser GO::AppHandle</p> <h3>new</h3>
<pre>  Usage   - $g = GO::Model::Graph-&gt;new;
  Returns - GO::Model::Graph;
  Args    -
</pre>
<p>Normally you would not create a graph object yourself - this is typically done for you by either a GO::Parser object or a GO::AppHandle object</p> <h3>create_iterator</h3>
<pre>  Usage   - $it = $graph-&gt;create_iterator(&quot;GO:0003677&quot;)
  Usage   - $it = $graph-&gt;create_iterator({acc=&gt;&quot;GO:0008045&quot;,
                                           direction=&gt;&quot;up&quot;});
  Returns - GO::Model::GraphIterator;
  Args    - accession no [optional] or GO::Model::Term [optional]
</pre>
<p>makes a GO::Model::GraphIterator, an object which traverses the graph</p> <h3>iterate</h3>
<pre>  Usage   - $graph-&gt;iterate(sub {$ni=shift;printf &quot;%s\n&quot;, $ni-&gt;term-&gt;name});
  Usage   - sub mysub {...}; $graph-&gt;iterate(\&amp;mysub);
  Returns -
  Args    -  CODE
</pre>
<p>iterates through the graph executing CODE on every GO::Model::GraphNodeInstance object</p> <h3>term_filter</h3>
<pre>  Alias   - node_filter
  Usage   - $terms =
               $graph-&gt;term_filter(sub {shift-&gt;term-&gt;name =~ /transmembrane/});
  Usage   - sub mysub {...}; $graph-&gt;iterate(\&amp;mysub);
  Returns -   ref to an array of GO::Model::Term objects
  Args    -  CODE
</pre>
<p>iterates through the graph executing CODE on every GO::Model::GraphNodeInstance object. If CODE returns true, that node will be returned</p> <h3>term_query</h3>
<pre>  Usage   - $terms = $graph-&gt;term_query({name=&gt;'/transmembrane/'});
  Usage   - $terms = $graph-&gt;term_query({acc=&gt;'GO:0008045'});
  Usage   - $terms = $graph-&gt;term_query('/transmembrane/');
  Returns - ref to an array of GO::Model::Term objects
  Args    - hashref of constraints
            OR name constraint as string
</pre>
<p>returns a set of terms matching query constraints. If the constraint value is enclosed in // a regexp match will be performed</p>
<p>constraints are ANDed. For more complex queries, use <b>node_filter()</b></p> <h3>subgraph</h3>
<pre>  Usage   - my $subgraph = $graph-&gt;subgraph({acc=&gt;&quot;GO:0008045&quot;});
  Returns - GO::Model::Graph
  Args    - as term_query()
</pre>
<p>creates a subgraph of the current graph containing the terms returned by a <b>term_query()</b> call and all paths to the root</p> <h3>subgraph_by_terms</h3>
<pre>  Usage   - my $subgraph = $graph-&gt;subgraph_by_terms($terms);
  Usage   - my $subgraph = $graph-&gt;subgraph_by_terms($terms,{partial=&gt;1});
  Returns - GO::Model::Graph
  Args    - GO::Model::Term listref
</pre>
<p>creates a subgraph of the current graph containing the specified terms</p>
<p>The path-to-top will be calculated for all terms and added to the subgraph, UNLESS the partial option is set; in this case a relationship between</p> <h3>get_all_nodes</h3>
<pre>  Usage   - my $node_listref = $graph-&gt;get_all_nodes();
  Synonyms- get_all_terms
  Returns - ref to an array of GO::Model::Term objects
  Args    - none
</pre>
<p>The returned array is UNORDERED</p>
<p>If you want the returned list ordered (eg breadth first or depth first) use the <b>create_iterator()</b> method to get a GO::Model::GraphIterator</p>
<p>See also GO::Model::Term</p> <h3>get_term</h3>
<pre>  Usage   - my $term = $graph-&gt;get_term($acc);
  Synonyms- get_node
  Returns - GO::Model::Term
  Args    - id
  returns a GO::Model::Term object for an accession no.
  the term must be in the Graph object
</pre>
<p>See also GO::Model::Term</p> <h3>get_term_by_name</h3>
<pre>  Usage   - my $term = $graph-&gt;get_term_by_name(&quot;blah&quot;);
  Returns - GO::Model::Term
  Args    - string
  returns a GO::Model::Term object for a name
  the term must be in the Graph object
</pre>
<p>CASE INSENSITIVE</p>
<p>See also GO::Model::Term</p> <h3>get_terms_by_subset</h3>
<pre>  Usage   - my $term = $graph-&gt;get_terms_by_subset(&quot;goslim_plant&quot;);
  Returns - GO::Model::Term
  Args    - string
  returns a GO::Model::Term object for a subset
  the term must be in the Graph object
</pre>
<p>CASE INSENSITIVE</p>
<p>See also GO::Model::Term</p> <h3>get_top_nodes</h3>
<pre>  Usage   - my $node_listref = $graph-&gt;get_top_nodes();
  Synonyms- get_top_terms
  Returns - ref to an array of GO::Model::Term objects
  Args    - none
</pre>
<p>usually returns 1 node - the root term</p>
<p>See also GO::Model::Term</p> <h3>get_leaf_nodes</h3>
<pre>  Usage   - my $node_listref = $graph-&gt;get_top_nodes();
  Synonyms- get_leaf_terms
  Returns - ref to an array of GO::Model::Term objects
  Args    - none
</pre>
<p>See also GO::Model::Term</p> <h3>is_leaf_node</h3>
<pre>  Usage   - if ($graph-&gt;is_leaf_node($acc)) {...}
  Returns - bool
  Args    - accession str
</pre>
<p>See also GO::Model::Term</p> <h3>seed_nodes</h3>
<pre>  Usage   - $nodes = $graph-&gt;seed_nodes;
  Returns - GO::Model::Term listref
  Args    - GO::Model::Term listref [optional]
</pre>
<p>gets/sets the &quot;seed&quot; nodes/terms - these are the terms the Graph is started from, e.g. for building a node ancestory graph, the seed term would be the leaf of this graph, but not term that are expanded or collpased from the ancestory graph.</p>
<p>This is mostly relevant if you are fetching your graphs from a database via go-db-perl</p>
<p>See also GO::Model::Term</p> <h3>focus_nodes</h3>
<pre>  Usage   - $nodes = $graph-&gt;focus_nodes;
  Synonyms- focus_terms
  Returns - GO::Model::Term listref
  Args    - GO::Model::Term listref [optional]
</pre>
<p>gets/sets the &quot;focus&quot; nodes/terms - these are the terms the Graph is centred around; for instance, if the graph was built around a query to &quot;endoplasmic*&quot; all the terms matching this string would be focused</p>
<p>This is mostly relevant if you are fetching your graphs from a database via go-db-perl</p>
<p>See also GO::Model::Term</p> <h3>is_focus_node</h3>
<pre>  Usage   - if ($g-&gt;is_focus_node($term)) {..}
  Returns - bool
  Args    - GO::Model::Term
</pre> <h3>add_focus_node</h3>
<pre>  Usage   - $g-&gt;add_focus_node($term)
  Returns -
  Args    - GO::Model::Term
</pre>
<p>See also GO::Model::Term</p> <h3>paths_to_top</h3>
<pre>  Usage   - my $paths = $graph-&gt;paths_to_top(&quot;GO:0005045&quot;);
  Returns - arrayref of GO::Model::Path objects
  Args    -
</pre>
<p>See also GO::Model::Path</p> <h3>node_count</h3>
<pre>  Usage   - my $count = $g-&gt;node_count
  Synonyms- term_count
  Returns - int
  Args    -
</pre>
<p>returns the number of terms/nodes in the graph</p>
<p>See also GO::Model::Term</p> <h3>n_associations</h3>
<pre>  Usage   - my $count = $g-&gt;n_associations($acc);
  Returns - int
  Args    -
</pre>
<p>if you parsed an association file into this graph, this will return the number of instances attached directly to acc</p>
<p>See also GO::Model::Association See also GO::Model::GeneProduct</p> <h3>n_deep_associations</h3>
<pre>  Usage   - my $count = $g-&gt;n_deep_associations($acc);
  Returns - int
  Args    -
</pre>
<p>if you parsed an association file into this graph, this will return the number of instances attached directly to acc OR to a node subsumed by acc</p>
<p>See also GO::Model::Association See also GO::Model::GeneProduct</p> <h3>n_children</h3>
<pre>  Usage   - $n = $graph-&gt;n_children('GO:0003677');
  Synonyms- n_sterms, n_subj_terms, n_subject_terms
  Returns - int
  Args    -
</pre>
<p>returns the number of DIRECT children/subject/subordinate terms beneath this one</p> <h3>n_parents</h3>
<pre>  Usage   - $n = $graph-&gt;n_parents(3677);
  Synonyms- n_oterms, n_obj_terms, n_object_terms
  Returns - int
  Args    -
</pre>
<p>returns the number of DIRECT parent/object/superordinate terms above this one</p> <h3>association_list</h3>
<pre>  Usage   - $assocs = $g-&gt;association_list('GO:0003677')
  Returns - listref of GO::Model::Association
  Args    - acc (string)
</pre>
<p>returns a list of association objects <b>directly</b> attached to the specified term</p>
<p>See also GO::Model::Association</p> <h3>get_direct_associations</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre>
<p>See also GO::Model::Association</p> <h3>deep_association_list</h3>
<pre>  Usage   - $assocs = $g-&gt;association_list('GO:0003677')
  Returns - listref of GO::Model::Association
  Args    - acc (string)
</pre>
<p>returns a list of association objects <b>directly and indirectly</b> attached to the specified term. (ie assocs attached to the term or to terms subsumed by the specified term).</p>
<p>See also GO::Model::Association</p> <h3>product_list</h3>
<pre>  Usage   - $prods = $g-&gt;product_list('GO:0003677')
  Returns - listref of GO::Model::GeneProduct
  Args    - acc (string)
</pre>
<p>returns a list of distinct gene product objects <b>directly</b> attached to the specified term.</p>
<p>See also GO::Model::GeneProduct</p> <h3>deep_product_list</h3>
<pre>  Usage   - $prods = $g-&gt;deep_product_list('GO:0003677')
  Returns - listref of GO::Model::GeneProduct
  Args    - acc (string)
</pre>
<p>returns a list of distinct gene product objects <b>directly and indirectly</b> attached to the specified term. (ie assocs attached to the term or to terms subsumed by the specified term).</p>
<p>See also GO::Model::GeneProduct</p> <h3>deep_product_count</h3>
<pre>  Usage   - $n_prods = $g-&gt;deep_product_count('GO:0003677')
  Returns - int
  Args    - acc (string)
</pre>
<p>returns a count of distinct gene product objects <b>directly and</b> <b>indirectly</b> attached to the specified term. performs transitive closure. will not count gene products twice</p>
<p>See also GO::Model::GeneProduct</p> <h3>get_relationships</h3>
<pre>  Usage   - my $rel_listref = $graph-&gt;get_relationships('GO:0003677');
  Returns - ref to an array of GO::Model::Relationship objects
  Args    - identifier/acc (string)
</pre>
<p>returns relationships which concern the specified term; the specified term can be the subject or object term in the relationship (ie child or parent)</p>
<p>See also GO::Model::Relationship</p> <h3>get_parent_relationships</h3>
<pre>  Usage   - my $rel_listref = $graph-&gt;get_parent_relationships('GO:0003677');
  Synonym - get_relationships_by_child
  Synonym - get_relationships_by_subj 
  Synonym - get_relationships_by_subject 
  Synonym - get_obj_relationships 
  Synonym - get_object_relationships
  Returns - ref to an array of GO::Model::Relationship objects
  Args    - identifier/acc (string)
</pre>
<p>See also GO::Model::Relationship</p> <h3>get_child_relationships</h3>
<pre>  Usage   - my $rel_listref = $graph-&gt;get_child_relationships('GO:0003677');
  Synonym - get_relationships_by_parent
  Synonym - get_relationships_by_obj 
  Synonym - get_relationships_by_object
  Synonym - get_subj_relationships
  Synonym - get_subject_relationships
  Returns - ref to an array of GO::Model::Relationship objects
  Args    - identifier/acc (string)
</pre>
<p>See also GO::Model::Relationship</p> <h3>get_all_relationships</h3>
<pre>  Usage   -
  Returns - GO::Model::Relationship list
  Args    -
</pre>
<p>returns all the relationships/statements in this graph</p>
<p>See also GO::Model::Relationship</p> <h3>get_parent_terms</h3>
<pre>  Usage   - my $term_lref = $graph-&gt;get_parent_terms($parent_term-&gt;acc);
  Synonym - get_obj_terms
  Synonym - get_object_terms
  Returns - ref to array of GO::Model::Term objs
  Args    - the accession of the query term
</pre>
<p>See also GO::Model::Term</p> <h3>get_parent_terms_by_type</h3>
<pre>  Usage   - 
  Synonym - get_obj_terms_by_type
  Synonym - get_object_terms_by_type
  Returns - ref to array of GO::Model::Term objs
  Args    - the accession of the query term
          - the type by which to constrain relationships
</pre>
<p>See also GO::Model::Term</p> <h3>get_recursive_parent_terms</h3>
<pre> Title   : get_recursive_parent_terms
 Usage   :
 Synonyms: get_recursive_obj_terms
 Synonyms: get_recursive_object_terms
 Function:
 Example :
 Returns : 
 Args    : accession of query term
</pre>
<p>See also GO::Model::Term</p> <h3>get_recursive_parent_terms_by_type</h3>
<pre> Title   : get_recursive_parent_terms_by_type
 Usage   :
 Synonyms: get_recursive_obj_terms_by_type
 Synonyms: get_recursive_object_terms_by_type
 Function:
 Example :
 Returns : 
 Args    :
</pre>
<p>if type is blank, gets all</p>
<p>See also GO::Model::Term</p> <h3>get_reflexive_parent_terms</h3>
<pre> Title   : get_reflexive_parent_terms
 Usage   :
 Function:
 Example :
 Returns : 
 Args    : acc
</pre>
<p>returns parent terms plus the term (for acc) itself</p>
<p>[reflexive transitive closure of relationships in upward direction]</p>
<p>See also GO::Model::Term</p> <h3>get_reflexive_parent_terms_by_type</h3>
<pre> Title   : get_reflexive_parent_terms_by_type
 Usage   :
 Function:
 Example :
 Returns : listref of terms
 Args    : acc, type
</pre>
<p>closure of relationship including the term itself</p>
<p>See also GO::Model::Term</p> <h3>get_child_terms</h3>
<pre>  Usage   - my $term_lref = $graph-&gt;get_child_terms($parent_term-&gt;acc);
  Synonym - get_subj_terms
  Synonym - get_subject_terms
  Returns - ref to array of GO::Model::Term objs
  Args    -
</pre>
<p>See also GO::Model::Term</p> <h3>get_child_terms_by_type</h3>
<pre>  Synonym - get_subj_terms_by_type
  Synonym - get_subject_terms_by_type
  Returns - ref to array of GO::Model::Term objs
  Args    - the accession of the query term
          - the type by which to constrain relationships
</pre>
<p>See also GO::Model::Term</p> <h3>get_recursive_child_terms</h3>
<pre> Title   : get_recursive_child_terms
 Usage   :
 Synonyms: get_recursive_subj_terms
 Synonyms: get_recursive_subject_terms
 Function:
 Example :
 Returns : a reference to an array of L&lt;GO::Model::Term&gt; objects
 Args    : the accession of the query term
</pre>
<p>See also GO::Model::Term</p> <h3>get_recursive_child_terms_by_type</h3>
<pre> Title   : get_recursive_child_terms_by_type
 Usage   :
 Synonyms: get_recursive_subj_terms_by_type
 Synonyms: get_recursive_subject_terms_by_type
 Function:
 Example :
 Returns : a reference to an array of L&lt;GO::Model::Term&gt; objects
 Args    : accession, type
</pre>
<p>if type is blank, gets all</p>
<p>See also GO::Model::Term</p> <h3>_get_recursive_related_terms_by_type</h3>
<pre> Title   : _get_recursive_related_terms_by_type
 Usage   :
 Function: Obtain all relationships of the given kind and type for the
           term identified by its accession, and recursively repeat
           this with all parents and children as query for parent and
           child relationships, respectively.
           This is an internal method.
 Example :
 Returns : A reference to an array of L&lt;GO::Model::Term&gt; objects.
 Args    : - the kind of relationship, either &quot;child&quot; or &quot;parent&quot;
           - the accession of the term with which to query
           - the type to which to constrain relationships (optional,
             all types if left undef)
           - TRUE if reflexive and FALSE otherwise (default FALSE)
</pre>
<p>See also GO::Model::Term</p> <h3>_get_related_terms_by_type</h3>
<pre>  Usage   - my $term_lref = $graph-&gt;_get_related_terms_by_type(&quot;child&quot;,$acc);
  Returns - ref to array of GO::Model::Term objs
  Args    - the kind of relationship, either &quot;child&quot; or &quot;parent&quot; 
          - the accession of the term for which to obtain rel.ships
          - the type by which to constrain relationships (optional,
            defaults to all terms if left undef)
</pre>
<p>This is an internal method.</p> <h3>get_parent_accs_by_type</h3>
<pre>  Usage   -
  Returns -
  Args    - acc, type
</pre> <h3>get_reflexive_parent_accs_by_type</h3>
<pre> Title   : get_reflexive_parent_accs_by_type
 Usage   :
 Function:
 Example :
 Returns : listref of terms
 Args    : acc, type
</pre>
<p>closure of relationship including the term itself</p>
<p>See also GO::Model::Term</p> <h3>get_relationships_between_terms</h3>
<pre> Title   : get_relationships_between_terms
 Usage   :
 Function:
 Example :
 Returns : [] of relationships
 Args    : parent id, child id
</pre>
<p>See also GO::Model::Relationship</p> <h3>get_parent_closure_hash_by_type</h3>
<pre> Title   : get_parent_closure_hash_by_type
 Usage   :
 Function: given a term-acc and relationship type, will give a hash that
           can be used to check if a term X is a parent of term Y
 Example :
 Returns : 
 Args    :
</pre>
<p>keys will be lower-cased</p> <h3>add_child_relationship</h3>
<p>See also GO::Model::Relationship</p> <h3>add_parent_relationship</h3>
<pre>    parent relationships are as valued as child relationships
</pre>
<p>See also GO::Model::Relationship</p> <h3>close_below</h3>
<pre>  Usage   - $graph-&gt;close_below(3677);
  Returns -
  Args    - term (as acc or GO::Model::Term object)
</pre>
<p>gets rid of everything below a node</p>
<p>used by AmiGO for when a user closes a term in the graph</p> <h3>find_roots</h3>
<pre>  Usage   - my $terms = $graph-&gt;find_roots;
  Returns - arrayref of GO::Model::Term objects
  Args    -
</pre>
<p>All terms withOUT a parent</p>
<p>See also GO::Model::Term</p> <h3>get_all_products</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre>
<p>See also GO::Model::GeneProduct</p> <h3>merge</h3>
<pre> Usage   - $g-&gt;merge($g2);
 Returns -
 Args    - GO::Model::Graph
</pre>
<p>merges two graphs</p> <h3>export</h3>
<pre>  Usage   - $graph-&gt;export({format=&gt;$format});
  Returns -
  Args    - opt hash
</pre>
<p>writes out the graph in any export format, including obo, go_ont, owl, png (graphviz) etc</p> <h3>to_xml</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>add_term</h3>
<pre> Usage   - $g-&gt;add_term($term)
 Returns - 
 Args    - GO::Model::Term
</pre> <h3>add_node</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre>
<p>synonym for add_term</p> <h3>add_relationship</h3>
<pre>  Usage   - $graph-&gt;add_relationship({acc1=&gt;from_id, acc2=&gt;to_id});
  Usage   - $graph-&gt;add_relationship($from_id, $to_id, $type});
  Usage   - $graph-&gt;add_relationship($obj, $subj, $type});
  Returns -
  Args    -
</pre>
<p>only one relationship between id1 and id2 is allowed</p>
<p>See also GO::Model::Relationship</p> <h3>add_buckets</h3>
<pre> Usage   -
 Returns -
 Args    -
</pre>
<p>adds bucket terms to non-leaf nodes</p>
<p>this is useful for making GO slims</p> <h3>to_text_output</h3>
<pre>  Usage   -
  Returns -
  Args    - fmt, assocs [bool]
</pre>
<p>hacky text output</p>
<p>this method should probably move out of the model code into output adapters</p>

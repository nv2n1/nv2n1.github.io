---
title: "GO::Model::Term(3)"
name: "go-model-term"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-model-term/"
description: "GO::Model::Term – a term or concept in an ontology"
---

<p>GO::Model::Term – a term or concept in an ontology</p> <h2>SYNOPSIS</h2>
<pre><code>  # From a file
  use GO::Parser;
  my $parser = new GO::Parser({handler=&gt;'obj'}); # create parser object
  $parser-&gt;parse("gene_ontology.obo"); # parse file -&gt; objects
  my $graph = $parser-&gt;handler-&gt;graph;  # get L&lt;GO::Model::Graph&gt; object
  my $term = $graph-&gt;get_term("GO:0001303");   # fetch a term by ID
  printf "Term %s %s\n", $term-&gt;name, $term-&gt;acc;  
  # From a GO Database (requires go-db-perl)
  my apph = GO::AppHandle-&gt;connect(-dbname=&gt;$dbname);
  my $term = $apph-&gt;get_term({acc=&gt;00003677});
  printf "Term:%s (%s)\nDefinition:%s\nSynonyms:%s\n",
    $term-&gt;name,
    $term-&gt;public_acc,
    $term-&gt;definition,
    join(", ", @{$term-&gt;synonym_list});</code></pre><h2>DESCRIPTION</h2>
<p>Represents an Ontology term; the same class is used for process, compartment and function</p>
<p>currently, a Term is not aware of its Relationships; to find out how a term is related to other terms, use the a GO::Model::Graph object, which will give you the GO::Model::Relationship objects; for example</p>

<pre>  $rels = $graph-&gt;get_parent_relationships($term-&gt;acc);
</pre> <h2>SEE ALSO</h2>
<p>GO::Model::Relationship GO::Model::Graph GO::Model::Xref GO::Model::Association</p> <h2>NOTES</h2>
<p>Like all the GO::Model::* classes, this uses accessor methods to get or set the attributes. by using the accessor method without any arguments gets the value of the attribute. if you pass in an argument, then the attribuet will be set according to that argument.</p>
<p>for single-valued attributes</p>

<pre>  # this sets the value of the attribute
  $my_object-&gt;attribute_name(&quot;my value&quot;);
  # this gets the value of the attribute
  $my_value = $my_object-&gt;attribute_name();
</pre>
<p>for lists:</p>

<pre>  # this sets the values of the attribute
  $my_object-&gt;attribute_name(\@my_values);
  # this gets the values of the attribute
  $my_values = $my_object-&gt;attribute_name();
</pre> <h3>acc</h3>
<pre>  Usage   - print $term-&gt;acc()
  Alias   - public_acc
  Returns -
  Args    -
</pre>
<p>accessor: gets/sets GO ID/accession [as an integer]</p>
<p>throws: exception if you try to pass in a non-integer</p>
<p>if you want to use IDs in the format GO:0000nnn, then use the method <b>public_acc()</b></p> <h3>name</h3>
<pre>  Usage   - print $term-&gt;name;
  Returns -
  Args    -
</pre>
<p>accessor: gets/sets &quot;name&quot; attribute</p> <h3>subset_list</h3>
<pre>  Usage   - foreach (@{$term-&gt;subset_list || []}) { printf &quot; $_\n&quot; }
  Returns - list of strings
  Args    - list of strings [optional]
</pre>
<p>List of subset Accs for a term</p>
<p>Subsets are also known as GO Slims</p> <h3>in_subset</h3>
<pre>  Usage   - if ($term-&gt;in_subset('goslim_prok');
  Returns - bool
  Args    - subset-name str
</pre>
<p>Tests if the term belongs to a subset</p> <h3>definition</h3>
<pre>  Usage   - print $term-&gt;definition;
  Returns -
  Args    -
</pre>
<p>accessor: gets/sets &quot;definition&quot; attribute</p> <h3>primary_xref</h3>
<pre> Title   : primary_xref
 Usage   :
 Function:
 Example :
 Returns : GO::Model::Xref
 Args    :
</pre>
<p>The same as <b>acc()</b>, except the ID is returned as a GO::Model::Xref rather than a string</p> <h3>comment</h3>
<pre> Title   : comment
 Usage   : $obj-&gt;comment($newval)
 Function: 
 Example : 
 Returns : value of comment (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>definition_dbxref_list</h3>
<pre> Title   : definition_dbxref_list
 Usage   : $obj-&gt;definition_dbxref(\@xrefs)
 Function: 
 Example : 
 Returns : definition_dbxref_list hashlist (of GO::Model::Xref)
 Args    : on set, new values (GO::Model::Xref hashlist)
</pre>
<p>GO::Model::Xref</p> <h3>add_definition_dbxref</h3>
<pre>  - Usage : $term-&gt;add_definition_dbxref($xref);
  - Args  : GO::Term::Xref
</pre>
<p>GO::Model::Xref</p> <h3>has_synonym</h3>
<pre>  Usage   - if ($term-&gt;has_synonym(&quot;autotrophy&quot;) {...}
  Returns - bool
  Args    - string
</pre> <h3>add_synonym</h3>
<pre>  Usage   - $term-&gt;add_synonym(&quot;calcineurin&quot;);
  Usage   - $term-&gt;add_synonym(@synonym_strings);
  Returns -
  Args    -
</pre>
<p>Adds a synonym; loses type information (the synonym type in blank)</p> <h3>synonym_list</h3>
<pre>  Usage   - my $syn_l = $term-&gt;synonym_list;
  Usage   - $term-&gt;synonym_list([$syn1, $syn2]);
  Returns - arrayref
  Args    - arrayref [optional]
</pre>
<p>accessor: gets/set list of synonyms [array reference]</p>
<p>each synonym is represented as a string - this method loses synonym typing information. If used as a setter, will set the type for each synonym to null</p> <h3>add_synonym_by_type</h3>
<pre>  Usage   - $term-&gt;add_synonym_by_type('exact', $syn);
  Returns -
  Args    -
</pre> <h3>synonyms_by_type</h3>
<pre>  Usage   - $synstrs = $term-&gt;synonyms_by_type('exact');
  Usage   - $term-&gt;synonyms_by_type('exact', \@exact_syns);
  Returns - arrayref of strings
  Args    - type string, arrayref of strings [optional]
</pre>
<p>in getter mode, gets a list of synonyms of a particular type</p>
<p>in setter mode, sets a list of synonyms for a particular type</p> <h3>alt_id_list</h3>
<pre>  Usage   - my $syn_l = $term-&gt;alt_id_list;
  Usage   - $term-&gt;alt_id_list([$syn1, $syn2]);
  Returns - arrayref
  Args    - arrayref [optional]
</pre>
<p>accessor: gets/set list of synonyms [array reference]</p> <h3>add_alt_id</h3>
<pre>  Usage   - $term-&gt;add_alt_id('GO:0000001');
  Returns -
  Args    - id string, or list of id strings
</pre> <h3>namespace (INHERITED)</h3>
<pre>  Usage   - print $term-&gt;namespace();     # getting the type
  Usage   - $term-&gt;namespace(&quot;molecular_function&quot;); # setting the type
  Alias   - type
  Alias   - term_type
  Alias   - category
  Alias   - ontology
  Returns - string representing type
  Args    - string represnting type [optional]
</pre>
<p>The OBO namespace for the GO::Model::Term or GO::Model::Relationship</p>
<p>This method is inherited from the superclass</p> <h3>set_namespace_by_code</h3>
<pre>  Usage   - $term-&gt;set_namespace_by_code(&quot;P&quot;);
  Returns - 
  Args    - String: M, P or C
</pre>
<p>Currently the mapping is hardcoded</p>

<pre>  ('F'=&gt;'molecular_function',
   'P'=&gt;'biological_process',
   'C'=&gt;'cellular_component');
</pre> <h3>get_code_from_namespace</h3>
<pre>  Usage   - $code = $term-&gt;get_code_from_namespace;
  Returns - String: M, P or F
  Args    - String (if omitted will use current namespace)
</pre>
<p>Returns the code for the current namespace (or any given namespace if supplied)</p> <h3>add_dbxref</h3>
<pre>  - Usage : $term-&gt;add_dbxref($xref);
  - Args  : GO::Term::Xref
</pre>
<p>GO::Model::Xref</p> <h3>dbxref_list</h3>
<pre>  - Usage : $term-&gt;dbxref_list($xref);
  - Args  : optional listref of GO::Term::Xref
  - Returns  : listref of GO::Term::Xref
</pre>
<p>accessor: gets/sets list of dbxref [array reference]</p> <h3>is_obsolete</h3>
<p>accessor: gets/set obsolete flag [boolean</p> <h3>is_root</h3>
<p>accessor: gets/set is_root flag [boolean]</p> <h2>TERM ASSOCIATION METHODS</h2> <h3>association_list</h3>
<pre>  Usage   - $assoc_l = $term-&gt;association_list
  Returns - arrayref of GO::Model::Association
  Args    - arrayref of GO::Model::Association [optional]
</pre>
<p>accessor: gets/set list of associations [array reference]</p>
<p>if this is undefined, the datasource will be queried for the associations</p> <h3>selected_association_list</h3>
<pre>  Usage   - $assoc_l = $term-&gt;selected_association_list
  Returns - arrayref of GO::Model::Association
  Args    - arrayref of GO::Model::Association [optional]
</pre>
<p>accessor: gets list of SELECTED associations [array reference]</p>
<p>[this method is only of use if you are using it in conjunction with GO::AppHandle in the go-db-perl distro]</p>
<p>this in not the total list of all associations associated with a term; if the term was created via a query on products, this will include those associations</p>
<p>GO::Model::Association</p> <h3>add_association</h3>
<pre>  Usage   - $term-&gt;add_association($assoc);
  Returns - 
  Args    - GO::Model::Association
</pre>
<p>GO::Model::Association</p> <h3>add_selected_association</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre>
<p>GO::Model::Association</p> <h3>association_hash</h3>
<p>returns associations as listref of unique GeneProduct objects</p>
<p>GO::Model::Association</p> <h3>get_all_associations</h3>
<pre>  Usage   - my $al = $term-&gt;get_all_associations
  Returns - GO::Model::Association list
  Args    -
</pre>
<p>returns all associations for the term and the terms beneath it in the GO DAG</p>
<p>same as $apph-&gt;get_all_associations($term)</p>
<p>GO::Model::Association</p> <h3>n_associations</h3>
<pre>  Usage   - my $n = $term-&gt;n_associations
  Returns -
  Args    -
</pre> <h3>product_list</h3>
<pre>  Usage   - $prods = $term-&gt;product_list
  Returns - L&lt;GO::Model::GeneProduct&gt; listref
  Args    -
</pre>
<p>Returns a reference to an array of gene products that are attached directly to this term.</p>
<p>(if the products have not been fetched, this method will call $term-&gt;association_list, cache the results, and use the associations to build the product list. succeeding calls of product_list to this term will hence be faster)</p>
<p>See GO::Model::GeneProduct</p> <h3>deep_product_list</h3>
<pre>  Usage   -
  Returns - GO::Model::GeneProduct listref
  Args    -
</pre>
<p>finds all products attached to this term and all terms below in the graph</p>
<p>GO::Model::GeneProduct</p> <h3>n_deep_products</h3>
<pre>  Usage   - my $count = $term-&gt;n_deep_products;
  Returns - int
  Args    - filter (hashref) - or string &quot;recount&quot;
</pre>
<p>gets the count for the *dsitinct* number of GO::Model::GeneProduct entries annotated at OR BELOW this level. if you have set the filters in GO::AppHandle then these filters will be used in determining the count.</p>
<p>Remember, if you did not explicitly set the filters, then the default filter will be used, which is [!IEA] (i.e. curated associations only, see www.geneontology.org for a discussion of evidence codes).</p>
<p>Note: currently only the speciesdb filter is respected. It turns out to be very expensive to do the set arithmetic for distinct recursive gene counts with different evidence combinations. Because each product belongs to one speciesdb only, the speciesdb counts are mutually exclusive, which makes this easier.</p>

<pre>  # get the number of gene products that have been annotated
  # as transcription factors in worm and fly discounting
  # uncurated automatic annotations
  $apph-&gt;filters({evcodes=&gt;[&quot;!IEA&quot;], speciesdbs=&gt;[&quot;SGD&quot;, &quot;FB&quot;]});
  $term = $apph-&gt;get_term({name=&gt;&quot;transcription factor&quot;});
  print $term-&gt;n_deep_products;
</pre>
<p>The count will be cached, so if you alter the filter parameters be sure to get a recount like this:</p>

<pre>  my $count = $term-&gt;n_deep_products(&quot;recount&quot;);
</pre>
<p>TODO: make the recount automatic if the filter is changed</p>
<p>PERFORMANCE NOTE 1: When you ask the AppHandle to give you a list of GO::Model::Term objects, it may decide to populate this attribute when building the terms in a fast and efficient way. Therefore you should avoid setting the filters *after* you have created the objects otherwise it will have to refetch all these values slowing things down.</p>
<p>PERFORMANCE NOTE 2: If you are using the SQL GO::AppHandle implementation, then this call will probably involve a query to the *gene_produc_count* table. If you populated the database you are using yourself, make sure this table is filled otherwise this will be an expensive query.</p>
<p>GO::Model::GeneProduct</p> <h3>n_products</h3>
<pre>  Usage   - as n_deep_products
  Returns -
  Args    -
</pre>
<p>see docs for n_deep_products</p>
<p>gets a count of products AT THIS LEVEL ONLY</p>
<p>GO::Model::GeneProduct</p> <h3>loadtime</h3>
<pre> Title   : loadtime
 Usage   :
 Function:
 Example :
 Returns : time term was loaded into datasource
 Args    : none
</pre>

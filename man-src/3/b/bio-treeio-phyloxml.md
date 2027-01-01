---
title: "Bio::TreeIO::phyloxml(3)"
name: "bio-treeio-phyloxml"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-treeio-phyloxml/"
description: "Bio::TreeIO::phyloxml – TreeIO implementation for parsing PhyloXML format."
---

<p>Bio::TreeIO::phyloxml – TreeIO implementation for parsing PhyloXML format.</p> <h2>SYNOPSIS</h2>
<pre><code>  # do not use this module directly
  use Bio::TreeIO;
  my $treeio = Bio::TreeIO-&gt;new(-format =&gt; 'phyloxml',
                                -file =&gt; 'tree.dnd');
  my $tree = $treeio-&gt;next_tree;</code></pre><h2>DESCRIPTION</h2>
<p>This module handles parsing and writing of phyloXML format.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted viax the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Mira Han</h2>
<p>Email mirhan@indiana.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_tree</h3>
<pre> Title   : next_tree
 Usage   : my $tree = $treeio-&gt;next_tree
 Function: Gets the next tree in the stream
 Returns : Bio::Tree::TreeI
 Args    : none
</pre> <h3>add_attribute</h3>
<pre> Title   : add_phyloXML_annotation
 Usage   : my $node = $treeio-&gt;add_phyloXML_annotation(-obj=&gt;$node, -attr=&gt;&quot;id_source = \&quot;A\&quot;&quot;)
 Function: add attributes to an object 
 Returns : the node that we added annotations to
 Args    : -obj   =&gt; object that will have the Annotation. (Bio::Tree::AnnotatableNode)
           -attr  =&gt; string in the form &quot;A = B&quot;, where A is the attribute name and B is the attribute value
</pre> <h3>add_phyloXML_annotation</h3>
<pre> Title   : add_phyloXML_annotation
 Usage   : my $node = $treeio-&gt;add_phyloXML_annotation(-obj=&gt;$node, -xml=&gt;$xmlstring)
           my $tree = $treeio-&gt;add_phyloXML_annotation('-obj'=&gt;$tree, '-xml'=&gt;'&lt;sequence_relation id_ref_0=&quot;A&quot; id_ref_1=&quot;B&quot; type=&quot;orthology&quot;/&gt;')
 Function: add annotations to a node in the phyloXML format string
 Returns : the node that we added annotations to
 Args    : -obj   =&gt; object that will have the Annotation. (Bio::Tree::AnnotatableNode)
           -xml  =&gt; string in phyloXML format that describes the annotation for the node
</pre> <h3>write_tree</h3>
<pre> Title   : write_tree
 Usage   : $treeio-&gt;write_tree($tree);
 Function: Write a tree out to data stream in phyloxml format
 Returns : none
 Args    : Bio::Tree::TreeI object
</pre> <h3>_write_tree_Helper_annotatableNode</h3>
<pre> Title   : _write_tree_Helper_annotatableNode
 Usage   : internal method used by write_tree, not to be used directly
 Function: recursive helper function of write_tree for the annotatableNodes. 
           translates annotations into xml elements.
 Returns : string describing the node
 Args    : Bio::Node::AnnotatableNode object, string
</pre> <h3>_write_tree_Helper_generic</h3>
<pre> Title   : _write_tree_Helper_generic
 Usage   : internal method used by write_tree, not to be used directly
 Function: recursive helper function of write_tree for generic NodesI. 
           all tags are translated into property elements.
 Returns : string describing the node
 Args    : Bio::Node::NodeI object, string
</pre> <h3>_relation_to_string</h3>
<pre> Title   : _relation_to_string
 Usage   : internal method used by write_tree, not to be used directly
 Function: internal function used by write_tree to translate Annotation::Relation objects into xml elements. 
 Returns : string describing the node
 Args    : Bio::Node::AnnotatableNode (or Bio::SeqI) object that contains the Annotation::Relation, 
           the Annotation::Relation object, 
           the string
</pre> <h3>read_annotation</h3>
<pre> Title   : read_annotation
 Usage   : $treeio-&gt;read_annotation(-obj=&gt;$node, -path=&gt;$path, -attr=&gt;1);
 Function: read text value (or attribute value) of the annotations corresponding to the element path 
 Returns : list of text values of the annotations matching the path
 Args    : -obj   =&gt; object that contains the Annotation. (Bio::Tree::AnnotatableNode or Bio::SeqI)
           -path  =&gt; path of the nested elements
           -attr  =&gt; Boolean value to indicate whether to get the attribute of the element or the text value. 
                    (default is 0, meaning text value is returned)
</pre> <h2>Methods for parsing the XML document</h2> <h3>processXMLNode</h3>
<pre> Title   : processXMLNode
 Usage   : $treeio-&gt;processXMLNode
 Function: read the XML node and process according to the node type
 Returns : none
 Args    : none
</pre> <h3>processAttribute</h3>
<pre> Title   : processAttribute
 Usage   : $treeio-&gt;processAttribute(\%hash_for_attribute);
 Function: reads the attributes of the current element into a hash
 Returns : none
 Args    : hash reference where the attributes will be stored.
</pre> <h3>element_phylogeny</h3>
<pre> Title   : element_phylogeny
 Usage   : $treeio-&gt;element_phylogeny
 Function: initialize the parsing of a tree
 Returns : none 
 Args    : none
</pre> <h3>end_element_phylogeny</h3>
<pre> Title   : end_element_phylogeny
 Usage   : $treeio-&gt;end_element_phylogeny
 Function: ends the parsing of a tree building a Tree::TreeI object.
 Returns : Tree::TreeI
 Args    : none
</pre> <h3>element_clade</h3>
<pre> Title   : element_clade
 Usage   : $treeio-&gt;element_clade
 Function: initialize the parsing of a node
           creates a new AnnotatableNode with annotations
 Returns : none 
 Args    : none
</pre> <h3>end_element_clade</h3>
<pre> Title   : end_element_clade
 Usage   : $treeio-&gt;end_element_clade
 Function: ends the parsing of a node
 Returns : none 
 Args    : none
</pre> <h3>element_relation</h3>
<pre> Title   : element_relation
 Usage   : $treeio-&gt;element_relation
 Function: starts the parsing of clade relation &amp; sequence relation
 Returns : none 
 Args    : none
</pre> <h3>end_element_relation</h3>
<pre> Title   : end_element_relation
 Usage   : $treeio-&gt;end_element_relation
 Function: ends the parsing of clade relation &amp; sequence relation
 Returns : none 
 Args    : none
</pre> <h3>element_default</h3>
<pre> Title   : element_default
 Usage   : $treeio-&gt;element_default
 Function: starts the parsing of all other elements
 Returns : none 
 Args    : none
</pre> <h3>end_element_default</h3>
<pre> Title   : end_element_default
 Usage   : $treeio-&gt;end_element_default
 Function: ends the parsing of all other elements
 Returns : none 
 Args    : none
</pre> <h3>annotateNode</h3>
<pre> Title   : annotateNode
 Usage   : $treeio-&gt;annotateNode($element, $ac)
 Function: adds text value and attributes to the AnnotationCollection 
           that has element name as key. If there are nested elements, 
           optional AnnotationCollections are added recursively, 
           with the nested element name as key.
           The structure of each AnnotationCollection is 
           'element' =&gt; AnnotationCollection {
               '_text' =&gt; SimpleValue (text value)
               '_attr' =&gt; AnnotationCollection { 
                   attribute1 =&gt; SimpleValue (attribute value 1)
                   attribute2 =&gt; SimpleValue (attribute value 2)
                   ...
               } 
               ['nested element' =&gt; AnnotationCollection ]
           }
 Returns : none 
 Args    : none
</pre> <h2>Methods for exploring the document</h2> <h3>current_attr</h3>
<pre> Title   : current_attr
 Usage   : $attr_hash = $treeio-&gt;current_attr;
 Function: returns the attribute hash for current item
 Returns : reference of the attribute hash
 Args    : none
</pre> <h3>prev_attr</h3>
<pre> Title   : prev_attr
 Usage   : $hash_ref = $treeio-&gt;prev_attr
 Function: returns the attribute hash for previous item
 Returns : reference of the attribute hash
 Args    : none
</pre> <h3>current_element</h3>
<pre> Title   : current_element
 Usage   : $element = $treeio-&gt;current_element
 Function: returns the name of the current element
 Returns : string (element name)
 Args    : none
</pre> <h3>prev_element</h3>
<pre> Title   : prev_element
 Usage   : $element = $treeio-&gt;current_element
 Function: returns the name of the previous element
 Returns : string (element name)
 Args    : none
</pre> <h3>treetype</h3>
<pre> Title   : treetype
 Usage   : $obj-&gt;treetype($newval)
 Function: returns the tree type (default is Bio::Tree::Tree)
 Returns : value of treetype
 Args    : newvalue (optional)
</pre> <h3>nodetype</h3>
<pre> Title   : nodetype
 Usage   : $obj-&gt;nodetype($newval)
 Function: returns the node type (default is Bio::Node::AnnotatableNode)
 Returns : value of nodetype
 Args    : newvalue (optional)
</pre> <h2>Methods for implementing to_string callback for AnnotatableNode</h2> <h3>node_to_string</h3>
<pre> Title   : node_to_string
 Usage   : $annotatablenode-&gt;to_string_callback(\&amp;node_to_string)
 Function: set as callback in AnnotatableNode, prints the node information in string 
 Returns : string of node information
 Args    : none
</pre> <h3>print_annotation</h3>
<pre> Title   : print_annotation
 Usage   : $str = $annotatablenode-&gt;print_annotation($str, $annotationcollection)
 Function: prints the annotationCollection in a phyloXML format.
 Returns : string of annotation information
 Args    : string to which the Annotation should be concatenated to,
           annotationCollection that holds the Annotations
</pre> <h3>print_attr</h3>
<pre> Title   : print_attr
 Usage   : $str = $annotatablenode-&gt;print_attr($str, $annotationcollection)
 Function: prints the annotationCollection in a phyloXML format.
 Returns : string of attributes
 Args    : string to which the Annotation should be concatenated to,
           AnnotationCollection that holds the attributes
</pre> <h3>print_sequence_annotation</h3>
<pre> Title   : print_sequence_annotation
 Usage   : $str = $node-&gt;print_seq_annotation( $str, $seq );
 Function: prints the Bio::Seq object associated with the node 
           in a phyloXML format.
 Returns : string that describes the sequence
 Args    : string to which the Annotation should be concatenated to,
           Seq object to print in phyloXML
</pre>

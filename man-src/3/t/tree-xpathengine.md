---
title: "Tree::XPathEngine(3)"
name: "tree-xpathengine"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-xpathengine/"
description: "Tree::XPathEngine – a re-usable XPath engine"
---

<p>Tree::XPathEngine – a re-usable XPath engine</p> <h2>DESCRIPTION</h2>
<p>This module provides an XPath engine, that can be re-used by other module/classes that implement trees.</p>
<p>It is designed to be compatible with Class::XPath, ie it passes its tests if you replace Class::XPath by Tree::XPathEngine.</p>
<p>This code is a more or less direct copy of the XML::XPath module by Matt Sergeant. I only removed the XML processing part (that parses an XML document and load it as a tree in memory) to remove the dependency on XML::Parser, applied a couple of patches, removed a whole bunch of XML specific things (comment, processing inistructions, namespaces...), renamed a whole lot of methods to make Pod::Coverage happy, and changed the docs.</p>
<p>The article eXtending XML XPath, http://www.xmltwig.com/article/extending_xml_xpath/ should give authors who want to use this module enough background to do so.</p>
<p>Otherwise, my email is below ;--)</p>
<p><b>WARNING</b>: while the underlying code is rather solid, this module most likely lacks docs.</p>
<p>As they say, &quot;patches welcome&quot;... but I am also interested in any experience using this module, what were the tricky parts, and how could the code or the docs be improved.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tree::XPathEngine;
    
    my $tree= my_tree-&gt;new( ...);
    my $xp = Tree::XPathEngine-&gt;new();
    
    my @nodeset = $xp-&gt;find('/root/kid/grankid[1]'); # find all first grankids
    package tree;
    # needs to provide these methods
    sub xpath_get_name              { ... }
    sub xpath_get_next_sibling      { ... }
    sub xpath_get_previous_sibling  { ... }
    sub xpath_get_root_node         { ... }
    sub xpath_get_parent_node       { ... }
    sub xpath_get_child_nodes       { ... }
    sub xpath_is_element_node       { return 1; }
    sub xpath_cmp                   { ... }
    sub xpath_get_attributes        { ... } # only if attributes are used
    sub xpath_to_literal            { ... } # only if you want to use findnodes_as_string or findvalue</code></pre> <h2>API</h2>
<p>The API of Tree::XPathEngine itself is extremely simple to allow you to get going almost immediately. The deeper API's are more complex, but you shouldn't have to touch most of that.</p> <h3>new %options</h3>
<p><i>options</i></p>
<dl> 
<dt>xpath_name_re</dt> 
<dd>a regular expression used to match names (node names or attribute names) by default it is qr/[A-Za-z_][\w.-]*/ in order to work under perl 5.6.n, but you might want to use something like qr/\p{L}[\w.-]*/ in 5.8.n, to accommodate letter outside of the ascii range.</dd>
</dl> <h3>findnodes ($path, $context)</h3>
<p>Returns a list of nodes found by $path, in context $context. In scalar context returns an &quot;Tree::XPathEngine::NodeSet&quot; object.</p> <h3>findnodes_as_string ($path, $context)</h3>
<p>Returns the text values of the nodes</p> <h3>findvalue ($path, $context)</h3>
<p>Returns either a &quot;Tree::XPathEngine::Literal&quot;, a &quot;Tree::XPathEngine::Boolean&quot; or a &quot;Tree::XPathEngine::Number&quot; object. If the path returns a NodeSet, $nodeset-&gt;xpath_to_literal is called automatically for you (and thus a &quot;Tree::XPathEngine::Literal&quot; is returned). Note that for each of the objects stringification is overloaded, so you can just print the value found, or manipulate it in the ways you would a normal perl value (e.g. using regular expressions).</p> <h3>exists ($path, $context)</h3>
<p>Returns true if the given path exists.</p> <h3>matches($node, $path, $context)</h3>
<p>Returns true if the node matches the path.</p> <h3>find ($path, $context)</h3>
<p>The find function takes an XPath expression (a string) and returns either a Tree::XPathEngine::NodeSet object containing the nodes it found (or empty if no nodes matched the path), or one of Tree::XPathEngine::Literal (a string), Tree::XPathEngine::Number, or Tree::XPathEngine::Boolean. It should always return something - and you can use -&gt;<b>isa()</b> to find out what it returned. If you need to check how many nodes it found you should check $nodeset-&gt;size. See Tree::XPathEngine::NodeSet.</p> <h3>XPath variables</h3>
<p>XPath lets you use variables in expressions (see the XPath spec: &lt;http://www.w3.org/TR/xpath&gt;).</p>
<dl> 
<dt>set_var ($var_name, $val)</dt> 
<dd>sets the variable $var_name to val</dd> 
<dt>get_var ($var_name)</dt> 
<dd>get the value of the variable (there should be no need to use this method from outside the module, but it looked silly to have &quot;set_var&quot; and &quot;_get_var&quot;).</dd>
</dl> <h2>How to use this module</h2>
<p>The purpose of this module is to add XPah support to generic tree modules.</p>
<p>It works by letting you create a Tree::XPathEngine object, that will be called to resolve XPath queries on a context. The context is a node (or a list of nodes) in a tree.</p>
<p>The tree should share some characteristics with a XML tree: it is made of nodes, there are 2 kinds of nodes, document (the whole tree, the root of the tree is a child of this node), elements(regular nodes in the tree) and attributes.</p>
<p>Nodes in the tree are expected to provide methods that will be called by the XPath engine to resolve the query. Not all of the possible methods need be available, depending on the type of XPath queries that need to be supported: for example if the nodes do not have a text value then there is no need for a &quot;string_value&quot; method, and XPath queries cannot include the &quot;string()&quot; function (using it will trigger a <b>runtime</b> error).</p>
<p>Most of the expected methods are usual methods for a tree module, so it should not be too difficult to implement them, by aliasing existing methods to the required ones.</p>
<p>Just in case, here is a fast way to alias for example your own &quot;parent&quot; method to the &quot;get_parent_node&quot; needed by Tree::XPathEngine:</p>

<pre>  *get_parent_node= *parent; # in the node package
</pre>
<p>The XPath engine expects the whole tree and attributes to be full blown objects, which provide a set of methods similar to nodes. If they are not, see below for ways to &quot;fake&quot; it.</p> <h3>Methods to be provided by the nodes</h3>
<dl> 
<dt>xpath_get_name</dt> 
<dd>returns the name of the node. <p>Not used for the document.</p> </dd> 
<dt>xpath_string_value</dt> 
<dd>The text corresponding to the node, used by the &quot;string()&quot; function (for queries like &quot;//foo[string()=&quot;bar&quot;]&quot;)</dd> 
<dt>xpath_get_next_sibling</dt> 
 
<dt>xpath_get_previous_sibling</dt> 
 
<dt>xpath_get_root_node</dt> 
<dd>returns the document object. see &quot;Document object&quot; below for more details.</dd> 
<dt>xpath_get_parent_node</dt> 
<dd>The parent of the root of the tree is the document node. <p>The parent of an attribute is its element.</p> </dd> 
<dt>xpath_get_child_nodes</dt> 
<dd>returns a list of children. <p>note that the attributes are not children of an element</p> </dd> 
<dt>xpath_is_element_node</dt> 
 
<dt>xpath_is_document_node</dt> 
 
<dt>xpath_is_attribute_node</dt> 
 
<dt>xpath_is_text_node</dt> 
<dd>only if the tree includes textual nodes</dd> 
<dt>xpath_to_string</dt> 
<dd>returns the node as a string</dd> 
<dt>xpath_to_number</dt> 
<dd>returns the node value as a number object  <pre>  sub xpath_to_number
    { return XML::XPath::Number-&gt;new( $_[0]-&gt;xpath_string_value); }
    </pre> </dd> 
<dt>xpath_cmp ($node_a, $node_b)</dt> 
<dd>compares 2 nodes and returns -1, 0 or 1 depending on whether $a_node is before, equal to or after $b_node in the tree. <p>This is needed in order to return sorted results and to remove duplicates.</p> <p>See &quot;Ordering nodesets&quot; below for a ready-to-use sorting method if your tree does not have a &quot;cmp&quot; method</p> </dd>
</dl> <h3>Element specific methods</h3>
<dl> 
<dt>xpath_get_attributes</dt> 
<dd>returns the list of attributes, attributes should be objects that support the following methods:</dd>
</dl> <h2>Tricky bits</h2> <h3>Document object</h3>
<p>The original XPath works on XML, and is roughly speaking based on the DOM model of an XML document. As far as the XPath engine is concerned, it still deals with a DOM tree.</p>
<p>One of the possibly annoying consequences is that in the DOM the document itself is a node, that has a single element child, the root of the document tree. If the tree you want to use this module on doesn't follow that model, if its root element <b>is</b> the tree itself, then you will have to fake it.</p>
<p>This is how I did it in Tree::DAG_Node::XPath:</p>

<pre>  # in package Tree::DAG_Node::XPath
  sub xpath_get_root_node
  { my $node= shift;
    # The parent of root is a Tree::DAG_Node::XPath::Root
    # that helps getting the tree to mimic a DOM tree
    return $node-&gt;root-&gt;xpath_get_parent_node; 
  }
  sub xpath_get_parent_node
    { my $node= shift;
  
      return    $node-&gt;mother # normal case, any node but the root
                # the root parent is a Tree::DAG_Node::XPath::Root object
                # which contains the reference of the (real) root node
             || bless { root =&gt; $node }, 'Tree::DAG_Node::XPath::Root'; 
    }
  # class for the fake root for a tree
  package Tree::DAG_Node::XPath::Root;
    
  sub xpath_get_child_nodes   { return ( $_[0]-&gt;{root}); }
  sub address                 { return -1; } # the root is before all other nodes
  sub xpath_get_attributes    { return []  }
  sub xpath_is_document_node  { return 1   }
  sub xpath_is_element_node   { return 0   }
  sub xpath_is_attribute_node { return 0   }
</pre> <h3>Attribute objects</h3>
<p>If the attributes in the original tree are not objects, but simple fields in a hash, you can generate objects on the fly:</p>

<pre>  # in the element package
  sub xpath_get_attributes
    { my $elt= shift;
      my $atts= $elt-&gt;attributes; # returns a reference to a hash of attributes
      my $rank=-1;                # used for sorting
      my @atts= map { bless( { name =&gt; $_, value =&gt; $atts-&gt;{$_}, elt =&gt; $elt, rank =&gt; $rank -- }, 
                             'Tree::DAG_Node::XPath::Attribute') 
                    }
                     sort keys %$atts; 
      return @atts;
    }
  # the attribute package
  package Tree::DAG_Node::XPath::Attribute;
  use Tree::XPathEngine::Number;
  # not used, instead get_attributes in Tree::DAG_Node::XPath directly returns an
  # object blessed in this class
  #sub new
  #  { my( $class, $elt, $att)= @_;
  #    return bless { name =&gt; $att, value =&gt; $elt-&gt;att( $att), elt =&gt; $elt }, $class;
  #  }
  
  sub xpath_get_value         { return $_[0]-&gt;{value}; }
  sub xpath_get_name          { return $_[0]-&gt;{name} ; }
  sub xpath_string_value      { return $_[0]-&gt;{value}; }
  sub xpath_to_number         { return Tree::XPathEngine::Number-&gt;new( $_[0]-&gt;{value}); }
  sub xpath_is_document_node  { 0 }
  sub xpath_is_element_node   { 0 }
  sub xpath_is_attribute_node { 1 }
  sub to_string         { return qq{$_[0]-&gt;{name}=&quot;$_[0]-&gt;{value}&quot;}; }
  # Tree::DAG_Node uses the address field to sort nodes, which simplifies things quite a bit
  sub xpath_cmp { $_[0]-&gt;address cmp $_[1]-&gt;address }
  sub address  
    { my $att= shift;
      my $elt= $att-&gt;{elt};
      return $elt-&gt;address . ':' . $att-&gt;{rank};
    }
</pre> <h3>Ordering nodesets</h3>
<p>XPath query results must be sorted, and duplicates removed, so the XPath engine needs to be able to sort nodes.</p>
<p>I does so by calling the &quot;cmp&quot; method on nodes.</p>
<p>One of the easiest way to write such a method, for static trees, is to have a method of the object return its position in the tree as a number.</p>
<p>If that is not possible, here is a method that should work (note that it only compares elements):</p>

<pre> # in the tree element package
 
  sub xpath_cmp($$) 
    { my( $a, $b)= @_;
      if( UNIVERSAL::isa( $b, $ELEMENT))       # $ELEMENT is the tree element class
        { # 2 elts, compare them
                                  return $a-&gt;elt_cmp( $b);
              }
      elsif( UNIVERSAL::isa( $b, $ATTRIBUTE))  # $ATTRIBUTE is the attribute class
        { # elt &lt;=&gt; att, compare the elt to the att-&gt;{elt}
                                  # if the elt is the att-&gt;{elt} (cmp return 0) then -1, elt is before att
          return ($a-&gt;elt_cmp( $b-&gt;{elt}) ) || -1 ;
        }
      elsif( UNIVERSAL::isa( $b, $TREE))        # $TREE is the tree class
        { # elt &lt;=&gt; document, elt is after document
                                  return 1;
        } 
      else
        { die &quot;unknown node type &quot;, ref( $b); }
    }
 
  sub elt_cmp
    { my( $a, $b)=@_;
      # easy cases
      return  0 if( $a == $b);    
      return  1 if( $a-&gt;in($b)); # a starts after b 
      return -1 if( $b-&gt;in($a)); # a starts before b
      # ancestors does not include the element itself
      my @a_pile= ($a, $a-&gt;ancestors); 
      my @b_pile= ($b, $b-&gt;ancestors);
      # the 2 elements are not in the same twig
      return undef unless( $a_pile[-1] == $b_pile[-1]);
      # find the first non common ancestors (they are siblings)
      my $a_anc= pop @a_pile;
      my $b_anc= pop @b_pile;
      while( $a_anc == $b_anc) 
        { $a_anc= pop @a_pile;
          $b_anc= pop @b_pile;
        }
      # from there move left and right and figure out the order
      my( $a_prev, $a_next, $b_prev, $b_next)= ($a_anc, $a_anc, $b_anc, $b_anc);
      while()
        { $a_prev= $a_prev-&gt;_prev_sibling || return( -1);
          return 1 if( $a_prev == $b_next);
          $a_next= $a_next-&gt;_next_sibling || return( 1);
          return -1 if( $a_next == $b_prev);
          $b_prev= $b_prev-&gt;_prev_sibling || return( 1);
          return -1 if( $b_prev == $a_next);
          $b_next= $b_next-&gt;_next_sibling || return( -1);
          return 1 if( $b_next == $a_prev);
        }
    }
  sub in
    { my ($self, $ancestor)= @_;
      while( $self= $self-&gt;xpath_get_parent_node) { return $self if( $self ==  $ancestor); } 
    }
  sub ancestors
    { my( $self)= @_;
      while( $self= $self-&gt;xpath_get_parent_node) { push @ancestors, $self; }
      return @ancestors;
    }
  # in the attribute package
  sub xpath_cmp($$) 
    { my( $a, $b)= @_;
      if( UNIVERSAL::isa( $b, $ATTRIBUTE)) 
        { # 2 attributes, compare their elements, then their name 
          return ($a-&gt;{elt}-&gt;elt_cmp( $b-&gt;{elt}) ) || ($a-&gt;{name} cmp $b-&gt;{name});
        }
      elsif( UNIVERSAL::isa( $b, $ELEMENT))
        { # att &lt;=&gt; elt : compare the att-&gt;elt and the elt
          # if att-&gt;elt is the elt (cmp returns 0) then 1 (elt is before att)
          return ($a-&gt;{elt}-&gt;elt_cmp( $b) ) || 1 ;
        }
      elsif( UNIVERSAL::isa( $b, $TREE))
        { # att &lt;=&gt; document, att is after document 
          return 1;
        }
      else
        { die &quot;unknown node type &quot;, ref( $b); }
    }
</pre> <h2>XPath extension</h2>
<p>The module supports the XPath recommendation to the same extend as XML::XPath (that is, rather completely).</p>
<p>It includes a perl-specific extension: direct support for regular expressions.</p>
<p>You can use the usual (in Perl!) &quot;=~&quot; and &quot;!~&quot; operators. Regular expressions are / delimited (no other delimiter is accepted, \ inside regexp must be backslashed), the &quot;imsx&quot; modifiers can be used.</p>

<pre>  $xp-&gt;findnodes( '//@att[.=~ /^v.$/]'); # returns the list of attributes att
                                         # whose value matches ^v.$
</pre> <h2>TODO</h2>
<p>provide inheritable node and attribute classes for typical cases, starting with nodes where the root IS the tree, and where attributes are a simple hash (similar to what I did in Tree::DAG_Node).</p>
<p>better docs (patches welcome).</p> <h2>SEE ALSO</h2>
<p>Tree::DAG_Node::XPath for an exemple of using this module</p>
<p>&lt;http://www.xmltwig.com/article/extending_xml_xpath/&gt; for background information</p>
<p>Class::XPath, which is probably easier to use, but at this point supports much less of XPath that Tree::XPathEngine.</p> <h2>AUTHOR</h2>
<p>Michel Rodriguez, &quot;&lt;mirod@cpan.org&gt;&quot;</p>
<p>This code is heavily based on the code for XML::XPath by Matt Sergeant copyright 2000 Axkit.com Ltd</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-tree-xpathengine@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Tree-XPathEngine&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>  <h2>COPYRIGHT &amp; LICENSE</h2>
<p>XML::XPath Copyright 2000-2004 AxKit.com Ltd. Copyright 2006 Michel Rodriguez, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

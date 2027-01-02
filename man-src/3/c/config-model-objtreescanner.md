---
title: "Config::Model::ObjTreeScanner(3)"
name: "config-model-objtreescanner"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-objtreescanner/"
description: "Config::Model::ObjTreeScanner – Scan config tree and perform call-backs for each element or node"
---

<p>Config::Model::ObjTreeScanner – Scan config tree and perform call-backs for each element or node</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model ;
 # define configuration tree object
 my $model = Config::Model-&gt;new ;
 $model -&gt;create_config_class (
    name =&gt; "MyClass",
    element =&gt; [
        foo =&gt; {
            type =&gt; 'leaf',
            value_type =&gt; 'string'
        },
        bar =&gt; '*foo',
        baz =&gt; {
            type =&gt; 'hash',
            index_type =&gt; 'string' ,
            cargo =&gt; {
                type =&gt; 'leaf',
                value_type =&gt; 'string',
            },
        },
    ],
 ) ;
 my $inst = $model-&gt;instance(root_class_name =&gt; 'MyClass' );
 my $root = $inst-&gt;config_root ;
 # put some data in config tree the hard way
 $root-&gt;fetch_element('foo')-&gt;store('yada') ;
 $root-&gt;fetch_element('bar')-&gt;store('bla bla') ;
 $root-&gt;fetch_element('baz')-&gt;fetch_with_id('en')-&gt;store('hello') ;
 # put more data the easy way
 my $steps = 'baz:fr=bonjour baz:hr="dobar dan"';
 $root-&gt;load( steps =&gt; $steps ) ;
 # define leaf call back
 my $disp_leaf = sub {
      my ($scanner, $data_ref, $node,$element_name,$index, $leaf_object) = @_ ;
      $$data_ref .= "disp_leaf called for '". $leaf_object-&gt;name.
        "' value '".$leaf_object-&gt;fetch."'\n";
    } ;
 # simple scanner, (print all values)
 my $scan = Config::Model::ObjTreeScanner-&gt; new (
   leaf_cb =&gt; $disp_leaf, # only mandatory parameter
 ) ;
 my $result = '';
 $scan-&gt;scan_node(\$result, $root) ;
 print $result ;</code></pre><h2>DESCRIPTION</h2>
<p>This module creates an object that explores (depth first) a configuration tree.</p>
<p>For each part of the configuration tree, ObjTreeScanner object calls one of the subroutine reference passed during construction. (a call-back or a hook)</p>
<p>Call-back and hook routines are called:</p>
<ul> <li>For each node containing elements (including root node)</li> <li>For each element of a node. This element can be a list, hash, node or leaf element.</li> <li>For each item contained in a node, hash or list. This item can be a leaf or another node.</li>
</ul>
<p>To continue the exploration, these call-backs must also call the scanner. (i.e. perform another call-back). In other words the user's subroutine and the scanner play a game of ping-pong until the tree is completely explored.</p>
<p>Hooks routines are not required to resume the exploration, i.e. to call the scanner. This is done once the hook routine has returned.</p>
<p>The scanner provides a set of default callback for the nodes. This way, the user only have to provide call-backs for the leaves.</p>
<p>The scan is started with a call to &quot;scan_node&quot;. The first parameter of scan_node is a ref that is passed untouched to all call-back. This ref may be used to store whatever result you want.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>One way or another, the ObjTreeScanner object must be able to find all callback for all the items of the tree. All the possible call-back and hooks are listed below:</p>
<dl> 
<dt>leaf callback:</dt> 
<dd>&quot;leaf_cb&quot; is a catch-all generic callback. All other are specialized call-back : &quot;enum_value_cb&quot;, &quot;integer_value_cb&quot;, &quot;number_value_cb&quot;, &quot;boolean_value_cb&quot;, &quot;string_value_cb&quot;, &quot;uniline_value_cb&quot;, &quot;reference_value_cb&quot;, &quot;file_value_cb&quot;, &quot;dir_value_cb&quot;</dd> 
<dt>node callback:</dt> 
<dd>&quot;node_content_cb&quot; , &quot;node_dispatch_cb&quot;</dd> 
<dt>node hooks:</dt> 
<dd>&quot;node_content_hook&quot;</dd> 
<dt>element callback:</dt> 
<dd>All these call-backs are called on the elements of a node: &quot;list_element_cb&quot;, &quot;check_list_element_cb&quot;, &quot;hash_element_cb&quot;, &quot;node_element_cb&quot;, &quot;node_content_cb&quot;.</dd> 
<dt>element hooks:</dt> 
<dd>&quot;list_element_hook&quot;, &quot;hash_element_hook&quot;.</dd>
</dl>
<p>The user may specify callbacks them by passing a sub ref to the constructor:</p>

<pre>   $scan = Config::Model::ObjTreeScanner-&gt; new
  (
   list_element_cb =&gt; sub { ... },
   ...
  )
</pre>
<p>&quot;leaf_cb&quot; callback is mandatory. Other callbacks are provided by default.</p>
<p>Optional parameter:</p>
<dl> 
<dt>fallback</dt> 
<dd>Deprecated with version 2.159. This parameter is now ignored and default callbacks are always provided.</dd> 
<dt>auto_vivify</dt> 
<dd>Whether to create configuration objects while scanning (default is 1).</dd> 
<dt>check</dt> 
<dd>&quot;yes&quot;, &quot;no&quot; or &quot;skip&quot;.</dd>
</dl> <h2>Callback prototypes</h2> <h3>Leaf callback</h3>
<p>&quot;leaf_cb&quot; is called for each leaf of the tree. The leaf callback is called with the following parameters:</p>

<pre> ($scanner, $data_ref,$node,$element_name,$index, $leaf_object)
</pre>
<p>where:</p>
<ul> <li>$scanner is the scanner object.</li> <li>$data_ref is a reference that is first passed to the first call of the scanner. Then $data_ref is relayed through the various call-backs</li> <li>$node is the node that contain the leaf.</li> <li>$element_name is the element (or attribute) that contain the leaf.</li> <li>$index is the index (or hash key) used to get the leaf. This may be undefined if the element type is scalar.</li> <li>$leaf_object is a Config::Model::Value object.</li>
</ul> <h3>List element callback</h3>
<p>&quot;list_element_cb&quot; is called on all list element of a node, i.e. call on the list object itself and not in the elements contained in the list.</p>

<pre> ($scanner, $data_ref,$node,$element_name,@indexes)
</pre>
<p>@indexes is a list containing all the indexes of the list.</p>
<p>Example:</p>

<pre>  sub my_list_element_cb {
     my ($scanner, $data_ref,$node,$element_name,@idx) = @_ ;
     # custom code using $data_ref
     # resume exploration (if needed)
     foreach my $i (@idx){
         $scanner-&gt;scan_list($data_ref,$node,$element_name,$i);
     }
     # note: scan_list and scan_hash are equivalent
  }
</pre> <h3>List element hook</h3>
<p>&quot;list_element_hook&quot;: Works like the list element callback. Except that the calls to &quot;scan_list&quot; are not required. This is done once the hook returns.</p> <h3>Check list element callback</h3>
<p>&quot;check_list_element_cb&quot;: Like &quot;list_element_cb&quot;, but called on a check_list element.</p>

<pre> ($scanner, $data_ref,$node,$element_name, index, check_list_obj)
</pre>
<p>&quot;index&quot; is always undef as a check_list cannot be contained in a hash or list (yet)</p> <h3>Hash element callback</h3>
<p>&quot;hash_element_cb&quot;: Like &quot;list_element_cb&quot;, but called on a hash element.</p>

<pre> ($scanner, $data_ref,$node,$element_name,@keys)
</pre>
<p>@keys is an list containing all the keys of the hash.</p>
<p>Example:</p>

<pre>  sub my_hash_element_cb {
     my ($scanner, $data_ref,$node,$element_name,@keys) = @_ ;
     # custom code using $data_ref
     # resume exploration
     foreach my $k (@keys) {
         $scanner-&gt;scan_hash($data_ref,$node,$element_name,$key);
     }
  }
</pre> <h3>Hash element hook</h3>
<p>&quot;hash_element_hook&quot;: Works like the hash element callback. Except that the calls to &quot;scan_hash&quot; are not required. This is done once the hook returns.</p> <h3>Node content callback</h3>
<p>&quot;node_content_cb&quot;: This call-back is called foreach node (including root node).</p>

<pre> ($scanner, $data_ref,$node,@element_list)
</pre>
<p>@element_list contains all the element names of the node.</p>
<p>Example:</p>

<pre>  sub my_content_cb {
     my ($scanner, $data_ref,$node,@elements) = @_ ;
     # custom code using $data_ref
     # resume exploration
     foreach my $elt (@elements) {
         $scanner-&gt;scan_element($data_ref, $node,$elt);
     }
  }
</pre> <h3>Node content hook</h3>
<p>&quot;node_content_hook&quot;: This hook is called foreach node (including root node). Works like the node content call-back. Except that the calls to &quot;scan_element&quot; are not required. This is done once the hook returns.</p> <h3>Dispatch node callback</h3>
<p>&quot;node_dispatch_cb&quot;: Any callback specified in the hash is called for each instance of the specified configuration class. (this may include the root node).</p>
<p>For instance, if you have:</p>

<pre>  node_dispach_cb =&gt; {
    ClassA =&gt; \&amp;my_class_a_dispatch_cb,
    ClassB =&gt; \&amp;my_class_b_dispatch_cb,
  }
</pre>
<p>&amp;my_class_a_dispatch_cb is called for each instance of &quot;ClassA&quot; and &amp;my_class_b_dispatch_cb is called for each instance of &quot;ClassB&quot;.</p>
<p>They is called with the following parameters:</p>

<pre> ($scanner, $data_ref,$node,@element_list)
</pre>
<p>@element_list contains all the element names of the node.</p>
<p>Example:</p>

<pre>  sub my_class_a_dispatch_cb = {
     my ($scanner, $data_ref,$node,@element) = @_ ;
     # custom code using $data_ref
     # resume exploration
     foreach my $elt (@elements) {
         $scanner-&gt;scan_element($data_ref, $node,$elt);
     }
  }
</pre> <h3>Node element callback</h3>
<p>&quot;node_element_cb&quot; is called for each node contained within a node (i.e not with root node). This node can be held by a plain element or a hash element or a list element:</p>

<pre> ($scanner, $data_ref,$node,$element_name,$key, $contained_node)
</pre>
<p>$key may be undef if $contained_node is not a part of a hash or a list. $element_name and $key specifies the element name and key of the the contained node you want to scan. (passed with $contained_node) Note that $contained_node may be undef if &quot;auto_vivify&quot; is 0.</p>
<p>Example:</p>

<pre>  sub my_node_element_cb {
    my ($scanner, $data_ref,$node,$element_name,$key, $contained_node) = @_;
    # your custom code using $data_ref
    # explore next node
    $scanner-&gt;scan_node($data_ref,$contained_node);
  }
</pre> <h2>METHODS</h2> <h3>scan_node</h3>
<p>Parameters: &quot;($data_r,$node)&quot;</p>
<p>Explore the node and call either &quot;node_dispatch_cb&quot; (if the node class name matches the dispatch_node hash) <b>or</b> (e.g. xor) &quot;node_element_cb&quot; passing all element names.</p>
<p>&quot;up_cb&quot; is called once the first callback returns.</p> <h3>scan_element</h3>
<p>Parameters: &quot;($data_r,$node,$element_name)&quot;</p>
<p>Explore the element and call either &quot;hash_element_cb&quot;, &quot;list_element_cb&quot;, &quot;node_content_cb&quot; or a leaf call-back (the leaf call-back called depends on the Value object properties: enum, string, integer and so on)</p> <h3>scan_hash</h3>
<p>Parameters: &quot;($data_r,$node,$element_name,$key)&quot;</p>
<p>Explore the hash member (or hash value) and call either &quot;node_content_cb&quot; or a leaf call-back.</p> <h3>scan_list</h3>
<p>Parameters: &quot;($data_r,$node,$element_name,$index)&quot;</p>
<p>Just like &quot;scan_hash&quot;: Explore the list member and call either &quot;node_content_cb&quot; or a leaf call-back.</p> <h3>get_keys</h3>
<p>Parameters: &quot;($node, $element_name)&quot;</p>
<p>Returns an list containing the sorted keys of a hash element or returns an list containing (0.. last_index) of an list element.</p>
<p>Throws an exception if element is not an list or a hash element.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model,Config::Model::Node,Config::Model::Instance, Config::Model::HashId, Config::Model::ListId, Config::Model::CheckList, Config::Model::Value</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

---
title: "Bio::Annotation::TagTree(3)"
name: "bio-annotation-tagtree"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-annotation-tagtree/"
description: "Bio::Annotation::TagTree – AnnotationI with tree-like hierarchal key-value relationships ('structured tags') that can be represented as simple text."
---

<p>Bio::Annotation::TagTree – AnnotationI with tree-like hierarchal key-value relationships ('structured tags') that can be represented as simple text.</p> <h2>SYNOPSIS</h2>
<pre><code>   use Bio::Annotation::TagTree;
   use Bio::Annotation::Collection;
   my $col = Bio::Annotation::Collection-&gt;new();
   # data structure can be an array reference with a data structure
   # corresponding to that defined by Data::Stag:
   my $sv = Bio::Annotation::TagTree-&gt;new(-tagname =&gt; 'mytag1',
                                          -value =&gt; $data_structure);
   $col-&gt;add_Annotation($sv);
   # regular text passed is parsed based on the tagformat().
   my $sv2 = Bio::Annotation::TagTree-&gt;new(-tagname =&gt; 'mytag2',
                                          -tagformat =&gt; 'xml',
                                          -value =&gt; $xmltext);
   $col-&gt;add_Annotation($sv2);</code></pre><h2>DESCRIPTION</h2>
<p>This takes tagged data values and stores them in a hierarchal structured element-value hierarchy (complements of Chris Mungall's Data::Stag module). Data can then be represented as text using a variety of output formats (indention, itext, xml, spxr). Furthermore, the data structure can be queried using various means. See Data::Stag for details.</p>
<p>Data passed in using <b>value()</b> or the '-value' parameter upon instantiation can either be:</p>
<p>1) an array reference corresponding to the data structure for Data::Stag;</p>
<p>2) a text string in 'xml', 'itext', 'spxr', or 'indent' format. The default format is 'xml'; this can be changed using <b>tagformat()</b> prior to using <b>value()</b> or by passing in the proper format using '-tagformat' upon instantiation;</p>
<p>3) another Bio::Annotation::TagTree or Data::Stag node instance. In both cases a deep copy (duplicate) of the instance is generated.</p>
<p>Beyond checking for an array reference no format guessing occurs (so, for roundtrip tests ensure that the IO formats correspond). For now, we recommend when using text input to set <b>tagformat()</b> to one of these formats prior to data loading to ensure the proper Data::Stag parser is selected. After data loading, the <b>tagformat()</b> can be changed to change the text string format returned by <b>value()</b>. (this may be rectified in the future)</p>
<p>This Annotation type is fully BioSQL compatible and could be considered a temporary replacement for nested Bio::Annotation::Collections, at least until BioSQL and bioperl-db can support nested annotation collections.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via or the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Chris Fields</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $sv = Bio::Annotation::TagTree-&gt;new();
 Function: Instantiate a new TagTree object
 Returns : Bio::Annotation::TagTree object
 Args    : -value =&gt; $value to initialize the object data field [optional]
           -tagname =&gt; $tag to initialize the tagname [optional]
           -tagformat =&gt; format for output [optional]
                      (types 'xml', 'itext', 'sxpr', 'indent', default = 'itext')
           -node =&gt; Data::Stag node or Bio::Annotation::TagTree instance
</pre> <h2>AnnotationI implementing functions</h2> <h3>as_text</h3>
<pre> Title   : as_text
 Usage   : my $text = $obj-&gt;as_text
 Function: return the string &quot;Value: $v&quot; where $v is the value
 Returns : string
 Args    : none
</pre> <h3>display_text</h3>
<pre> Title   : display_text
 Usage   : my $str = $ann-&gt;display_text();
 Function: returns a string. Unlike as_text(), this method returns a string
           formatted as would be expected for the specific implementation.
           One can pass a callback as an argument which allows custom text
           generation; the callback is passed the current instance and any text
           returned
 Example :
 Returns : a string
 Args    : [optional] callback
</pre> <h3>hash_tree</h3>
<pre> Title   : hash_tree
 Usage   : my $hashtree = $value-&gt;hash_tree
 Function: For supporting the AnnotationI interface just returns the value
           as a hashref with the key 'value' pointing to the value
           Maybe reimplement using Data::Stag::hash()?
 Returns : hashrf
 Args    : none
</pre> <h3>tagname</h3>
<pre> Title   : tagname
 Usage   : $obj-&gt;tagname($newval)
 Function: Get/set the tagname for this annotation value.
           Setting this is optional. If set, it obviates the need to provide
           a tag to AnnotationCollection when adding this object.
 Example :
 Returns : value of tagname (a scalar)
 Args    : new value (a scalar, optional)
</pre> <h2>Specific accessors for TagTree</h2> <h3>value</h3>
<pre> Title   : value
 Usage   : $obj-&gt;value($newval)
 Function: Get/set the value for this annotation.
 Returns : value of value
 Args    : newvalue (optional)
</pre> <h3>tagformat</h3>
<pre> Title   : tagformat
 Usage   : $obj-&gt;tagformat($newval)
 Function: Get/set the output tag format for this annotation.
 Returns : value of tagformat
 Args    : newvalue (optional) - format for the data passed into value
           must be of values 'xml', 'indent', 'sxpr', 'itext', 'perl'
</pre> <h3>node</h3>
<pre> Title   : node
 Usage   : $obj-&gt;node()
 Function: Get/set the topmost Data::Stag node used for this annotation.  
 Returns : Data::Stag node implementation
           (default is Data::Stag::StagImpl)
 Args    : (optional) Data::Stag node implementation
           (optional)'copy' =&gt; flag to create a copy of the node
</pre> <h3>Data::Stag convenience methods</h3>
<p>Because Data::Stag uses blessed arrays and the core Bioperl class uses blessed hashes, TagTree uses an internal instance of a Data::Stag node for data storage. Therefore the following methods actually delegate to the Data:::Stag internal instance.</p>
<p>For consistency (since one could recursively check child nodes), methods retain the same names as Data::Stag. Also, no 'magic' (AUTOLOAD'ed) methods are employed, simply b/c full-fledged Data::Stag functionality can be attained by grabbing the Data::Stag instance using <b>node()</b>.</p> <h3>element</h3>
<pre> Title   : element
 Usage   :
 Function: Returns the element name (key name) for this node
 Example :
 Returns : scalar
 Args    : none
</pre> <h3>data</h3>
<pre> Title   : data
 Usage   :
 Function: Returns the data structure (array ref) for this node
 Example :
 Returns : array ref
 Args    : none
</pre> <h3>children</h3>
<pre> Title   : children
 Usage   :
 Function: Get the top-level array of Data::Stag nodes or (if the top level is
           a terminal node) a scalar value.
           This is similar to StructuredValue's get_values() method, with the
           key difference being instead of array refs and scalars you get either
           Data::Stag nodes or the value for this particular node.
           For consistency (since one could recursively check nodes),
           we use the same method name as Data::Stag children().
 Example :
 Returns : an array
 Args    : none
</pre> <h3>subnodes</h3>
<pre> Title   : subnodes
 Usage   :
 Function: Get the top-level array of Data::Stag nodes.  Unlike children(),
           this only returns an array of nodes (if this is a terminal node,
           no value is returned)
 Example :
 Returns : an array of nodes
 Args    : none
</pre> <h3>get</h3>
<pre> Title   : get
 Usage   : 
 Function: Returns the nodes or value for the named element or path
 Example : 
 Returns : returns array of nodes or a scalar (if node is terminal)
           dependent on wantarray
 Args    : none
</pre> <h3>find</h3>
<pre> Title   : find
 Usage   : 
 Function: Recursively searches for and returns the nodes or values for the
           named element or path
 Example : 
 Returns : returns array of nodes or scalars (for terminal nodes)
 Args    : none
</pre> <h3>findnode</h3>
<pre> Title   : findnode
 Usage   : 
 Function: Recursively searches for and returns a list of nodes
           of the given element path
 Example : 
 Returns : returns array of nodes
 Args    : none
</pre> <h3>findval</h3>
<pre> Title   : findval
 Usage   : 
 Function: 
 Example : 
 Returns : returns array of nodes or values
 Args    : none
</pre> <h3>addchild</h3>
<pre> Title   : addchild
 Usage   : $struct-&gt;addchild(['name' =&gt; [['foo'=&gt; 'bar1']]]);
 Function: add new child node to the current node.  One can pass in a node, TagTree,
           or data structure; for instance, in the above, this would translate
           to (in XML):
           &lt;name&gt;
             &lt;foo&gt;bar1&lt;/foo&gt;
           &lt;/name&gt;
 Returns : node
 Args    : first arg = element name
           all other args are added as tag-value pairs
</pre> <h3>add</h3>
<pre> Title   : add
 Usage   : $struct-&gt;add('foo', 'bar1', 'bar2', 'bar3');
 Function: add tag-value nodes to the current node.  In the above, this would
           translate to (in XML):
           &lt;foo&gt;bar1&lt;/foo&gt;
           &lt;foo&gt;bar2&lt;/foo&gt;
           &lt;foo&gt;bar3&lt;/foo&gt;
 Returns : 
 Args    : first arg = element name
           all other args are added as tag-value pairs
</pre> <h3>set</h3>
<pre> Title   : set
 Usage   : $struct-&gt;set('foo','bar');
 Function: sets a single tag-value pair in the current node.  Note this
           differs from add() in that this replaces any data already present
 Returns : node
 Args    : first arg = element name
           all other args are added as tag-value pairs
</pre> <h3>unset</h3>
<pre> Title   : unset
 Usage   : $struct-&gt;unset('foo');
 Function: unsets all key-value pairs of the passed element from the
           current node
 Returns : node
 Args    : element name
</pre> <h3>free</h3>
<pre> Title   : free
 Usage   : $struct-&gt;free
 Function: removes all data from the current node
 Returns : 
 Args    :
</pre> <h3>hash</h3>
<pre> Title   : hash
 Usage   : $struct-&gt;hash;
 Function: turns the tag-value tree into a hash, all data values are array refs
 Returns : hash
 Args    : first arg = element name
           all other args are added as tag-value pairs
</pre> <h3>pairs</h3>
<pre> Title   : pairs
 Usage   : $struct-&gt;pairs;
 Function: turns the tag-value tree into a hash, all data values are scalar
 Returns : hash
 Args    : first arg = element name
           all other args are added as tag-value pairs, note that duplicates
           will be lost
</pre> <h3>qmatch</h3>
<pre> Title    : qmatch
 Usage    : @persons = $s-&gt;qmatch('person', ('name'=&gt;'fred'));
 Function : returns all elements in the node tree which match the
            element name and the key-value pair
 Returns  : Array of nodes
 Args     : return-element str, match-element str, match-value str
</pre> <h3>tnodes</h3>
<pre> Title    : tnodes
 Usage    : @termini = $s-&gt;tnodes;
 Function : returns all terminal nodes below this node
 Returns  : Array of nodes
 Args     : return-element str, match-element str, match-value str
</pre> <h3>ntnodes</h3>
<pre> Title    : ntnodes
 Usage    : @termini = $s-&gt;ntnodes;
 Function : returns all nonterminal nodes below this node
 Returns  : Array of nodes
 Args     : return-element str, match-element str, match-value str
</pre> <h3>StructureValue-like methods</h3> <h3>get_all_values</h3>
<pre> Title    : get_all_values
 Usage    : @termini = $s-&gt;get_all_values;
 Function : returns all terminal node values
 Returns  : Array of values
 Args     : return-element str, match-element str, match-value str
</pre>
<p>This is meant to emulate the values one would get from StructureValue's <b>get_all_values()</b> method. Note, however, using this method dissociates the tag-value relationship (i.e. you only get the value list, no elements)</p>

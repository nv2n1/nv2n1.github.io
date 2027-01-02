---
title: "Config::Model::Node(3)"
name: "config-model-node"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-node/"
description: "Config::Model::Node – Class for configuration tree node"
---

<p>Config::Model::Node – Class for configuration tree node</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model;
 # define configuration tree object
 my $model = Config::Model-&gt;new;
 $model-&gt;create_config_class(
    name              =&gt; 'OneConfigClass',
    class_description =&gt; "OneConfigClass detailed description",
    element =&gt; [ # use array ref to keep element ordering
        X =&gt; {
            type       =&gt; 'leaf',
            value_type =&gt; 'enum',
            choice     =&gt; [qw/Av Bv Cv/]
            status     =&gt; 'deprecated',
            description =&gt; 'A description (can be long)',
            summary     =&gt; 'A summary',
        },
        Y =&gt; '*X', # same properties as X element
        Z =&gt; '*X', # same properties as X element
    ],
    accept =&gt; [
        'ip.*' =&gt; {
            type       =&gt; 'leaf',
            value_type =&gt; 'uniline',
            summary    =&gt; 'ip address',
        }
    ]
 );
 my $instance = $model-&gt;instance (root_class_name =&gt; 'OneConfigClass');
 my $root = $instance-&gt;config_root ;
 # X is not shown below because of its deprecated status
 print $root-&gt;describe,"\n" ;
 # name         value        type         comment
 # Y            [undef]      enum         choice: Av Bv Cv
 # Z            [undef]      enum         choice: Av Bv Cv
 # add some data
 $root-&gt;load( steps =&gt; 'Y=Av' );
 # add some accepted element, ipA and ipB are created on the fly
 $root-&gt;load( steps =&gt; q!ipA=192.168.1.0 ipB=192.168.1.1"! );
 # show also ip* element created in the last "load" call
 print $root-&gt;describe,"\n" ;
 # name         value        type         comment
 # Y            Av           enum         choice: Av Bv Cv
 # Z            [undef]      enum         choice: Av Bv Cv
 # ipA          192.168.1.0  uniline
 # ipB          192.168.1.1  uniline</code></pre><h2>DESCRIPTION</h2>
<p>This class provides the nodes of a configuration tree. When created, a node object gets a set of rules that defines its properties within the configuration tree.</p>
<p>Each node contain a set of elements. An element can contain:</p>
<ul> <li>A leaf element implemented with Config::Model::Value. A leaf can be plain (unconstrained value) or be strongly typed (values are checked against a set of rules).</li> <li>Another node.</li> <li>A collection of items: a list element, implemented with Config::Model::ListId. Each item can be another node or a leaf.</li> <li>A collection of identified items: a hash element, implemented with Config::Model::HashId. Each item can be another node or a leaf.</li>
</ul> <h2>Configuration class declaration</h2>
<p>A class declaration is made of the following parameters:</p>
<dl> 
<dt><b>name</b></dt> 
<dd>Mandatory &quot;string&quot; parameter. This config class name can be used by a node element in another configuration class.</dd> 
<dt><b>class_description</b></dt> 
<dd>Optional &quot;string&quot; parameter. This description is used while generating user interfaces.</dd> 
<dt><b>class</b></dt> 
<dd>Optional &quot;string&quot; to specify a Perl class to override the default implementation (Config::Model::Node). This Perl Class <b>must</b> inherit Config::Model::Node. Use with care.</dd> 
<dt><b>copyright</b></dt> 
<dd>Optional array of &quot;strings&quot;.</dd> 
<dt><b>license</b></dt> 
<dd>Optional string.</dd> 
<dt><b>element</b></dt> 
<dd>Mandatory &quot;array ref&quot; of elements of the configuration class :  <pre>  element =&gt; [ foo =&gt; { type = 'leaf', ... },
               bar =&gt; { type = 'leaf', ... }
             ]
    </pre> <p>See below for details on element declaration.</p> </dd> 
<dt><b>gist</b></dt> 
<dd>String used to construct a summary of the content of a node. This parameter is used by user interface to show users the gist of the content of this node. This parameter has no other effect. This string may contain element values in the form &quot;&quot;{foo} and @{a_hash_or_list}&quot;&quot;. When constructing the gist, &quot;{foo}&quot; is replaced by the value of element &quot;foo&quot;, and &quot;@{a_hash_of_list}&quot; is replaced by the number of elements of the hash or list element. <p>Resulting gist is trimmed of extra spaces.</p> </dd> 
<dt><b>rw_config</b></dt> 
<dd>Parameter used to load on demand configuration data. See Config::Model::BackendMgr for details.</dd> 
<dt><b>config_dir</b></dt> 
<dd>Configuration directory. See Config::Model::BackendMgr for details.</dd> 
<dt><b>accept</b></dt> 
<dd>Optional list of criteria (i.e. a regular expression to match ) to accept unknown elements. Each criteria has a list of specification that enable &quot;Config::Model&quot; to create a model snippet for the unknown element. <p>Example:</p>  <pre> accept =&gt; [
    'list.*' =&gt; {
        type  =&gt; 'list',
        cargo =&gt; {
            type       =&gt; 'leaf',
            value_type =&gt; 'string',
        },
    },
    'str.*' =&gt; {
        type       =&gt; 'leaf',
        value_type =&gt; 'uniline'
    },
  ]
    </pre> <p>All &quot;element&quot; parameters can be used in specifying accepted elements.</p> <p>If Text::Levenshtein::Damerau module is installed, a warning is issued if an accepted element is too close to an existing element.</p> <p>The parameter &quot;accept_after&quot; to specify where to insert the accepted element. This does not change much the behavior of the tree, but helps generate a more usable user interface.</p> <p>Example:</p>  <pre> element =&gt; [
    'Bug' =&gt; { type =&gt; 'leaf', value_type =&gt; 'uniline' } ,
 ]
 accept =&gt; [
    'Bug-.*' =&gt;  {
         value_type =&gt; 'uniline',
         type =&gt; 'leaf'
         accept_after =&gt; 'Bug' ,
    }
 ]
    </pre> <p>The model snippet above ensures that &quot;Bug-Debian&quot; is shown right after &quot;bug&quot;.</p> </dd>
</dl> <h2>Element declaration</h2> <h3>Element type</h3>
<p>Each element is declared with an array ref that contains all necessary information:</p>

<pre>  element =&gt; [
               foo =&gt; { ... }
             ]
</pre>
<p>This most important information from this hash ref is the mandatory <b>type</b> parameter. The <i>type</i> type can be:</p>
<dl> 
<dt>&quot;node&quot;</dt> 
<dd>The element is a node of a tree instantiated from a configuration class (declared with &quot;create_config_class( ... )&quot; in Config::Model). See &quot;Node element&quot;.</dd> 
<dt>&quot;warped_node&quot;</dt> 
<dd>The element is a node whose properties (mostly &quot;config_class_name&quot;) can be changed (warped) according to the values of one or more leaf elements in the configuration tree. See Config::Model::WarpedNode for details.</dd> 
<dt>&quot;leaf&quot;</dt> 
<dd>The element is a scalar value. See &quot;Leaf element&quot;</dd> 
<dt>&quot;hash&quot;</dt> 
<dd>The element is a collection of nodes or values (default). Each element of this collection is identified by a string (Just like a regular hash, except that you can set up constraint of the keys). See &quot;Hash element&quot;</dd> 
<dt>&quot;list&quot;</dt> 
<dd>The element is a collection of nodes or values (default). Each element of this collection is identified by an integer (Just like a regular perl array, except that you can set up constraint of the keys). See &quot;List element&quot;</dd> 
<dt>&quot;check_list&quot;</dt> 
<dd>The element is a collection of values which are unique in the check_list. See CheckList.</dd>
</dl>
<p>Other element properties are:</p>
<dl> 
<dt>&quot;class&quot;</dt> 
<dd>Override the default class for leaf, list and hash elements. The override class must inherit Config::Model::Value for leaf element, Config::Model::HashId for hash element and Config::Model::ListId for list element.</dd> 
<dt><b>level</b></dt> 
<dd>Level is used to set how configuration data is presented to the user in GUI. Possible level values are &quot;important&quot;, &quot;normal&quot; or &quot;hidden&quot;. <p>&lt;Important&gt; elements are shown to the user no matter what. &quot;hidden&quot; elements are, well, hidden. The mechanism used to show them is explained with the <i>warp</i> notion (See &quot;Warp: dynamic value configuration&quot; in Config::Model::Value for details).</p> </dd> 
<dt><b>status</b></dt> 
<dd>Possible values are &quot;obsolete&quot;, &quot;deprecated&quot; or &quot;standard&quot; (default). <p>Using a deprecated element issues a warning. Using an obsolete element raises an exception (See Config::Model::Exception.</p> </dd> 
<dt><b>summary</b></dt> 
<dd>Summry of the element. This may be used when generating user interfaces.</dd> 
<dt><b>description</b></dt> 
<dd>Long description of the element. This descriptions is used when generating user interfaces.</dd>
</dl> <h3>Node element</h3>
<p>When declaring a &quot;node&quot; element, you must also provide a &quot;config_class_name&quot; parameter. For instance:</p>

<pre> $model -&gt;create_config_class
   (
   name =&gt; &quot;ClassWithOneNode&quot;,
   element =&gt; [
                the_node =&gt; {
                              type =&gt; 'node',
                              config_class_name =&gt; 'AnotherClass',
                            },
              ]
   ) ;
</pre> <h3>Leaf element</h3>
<p>When declaring a &quot;leaf&quot; element, you must also provide a &quot;value_type&quot; parameter. See Config::Model::Value for more details.</p> <h3>Hash element</h3>
<p>When declaring a &quot;hash&quot; element, you must also provide a &quot;index_type&quot; parameter.</p>
<p>You can also provide a &quot;cargo_type&quot; parameter set to &quot;node&quot; or &quot;leaf&quot; (default).</p>
<p>See Config::Model::HashId and Config::Model::AnyId for more details.</p> <h3>List element</h3>
<p>You can also provide a &quot;cargo_type&quot; parameter set to &quot;node&quot; or &quot;leaf&quot; (default).</p>
<p>See Config::Model::ListId and Config::Model::AnyId for more details.</p> <h2>Declaration re-use</h2>
<p>Element names can be aliases to save typing:</p>

<pre>  element =&gt; [
    foo =&gt; { type = 'leaf', ... },
    bar =&gt; '*foo'
  ]
</pre>
<p>Since each element probably have different purpose, their description can be declared outside of the element list using aliases:</p>

<pre>  element =&gt; [
    foo =&gt; { type = 'leaf', ... },
    bar =&gt; '*foo',
  ],
  description =&gt; {
    foo =&gt; 'foo description'
    bar =&gt; 'bar description'
  }
</pre>
<p>The element properties &quot;summary&quot; and &quot;warp&quot; can also be aliased.</p>
<p>&quot;status&quot; and &quot;level&quot; can be factorized using a different mechanism:</p>

<pre>  element =&gt; [
    foo =&gt; { type = 'leaf', ... },
    bar =&gt; '*foo',
    baz =&gt; '*foo',
  ],
  status =&gt; { deprecated =&gt; ['bar']}
  level =&gt; { important =&gt; ['foo','baz']}
</pre> <h2>Constructor</h2>
<p>The &quot;new&quot; constructor accepts the following parameters:</p>
<dl> 
<dt>config_file</dt> 
<dd>Specify configuration file to be used by backend. This parameter may override a file declared in the model. Note that this parameter is not propagated in children nodes.</dd>
</dl> <h2>Introspection methods</h2> <h3>name</h3>
<p>Returns the location of the node, or its config class name (for root node).</p> <h3>get_type</h3>
<p>Returns &quot;node&quot;.</p> <h3>config_model</h3>
<p>Returns the <b>entire</b> configuration model (Config::Model object).</p> <h3>model</h3>
<p>Returns the configuration model of this node (data structure).</p> <h3>config_class_name</h3>
<p>Returns the configuration class name of this node.</p> <h3>instance</h3>
<p>Returns the instance object containing this node. Inherited from Config::Model::AnyThing</p> <h3>has_element</h3>
<p>Arguments: &quot;( name =&gt; element_name, [ type =&gt; searched_type ], [ autoadd =&gt; 1 ] )&quot;</p>
<p>Returns 1 if the class model has the element declared.</p>
<p>Returns 1 as well if &quot;autoadd&quot; is 1 (i.e. by default) and the element name is matched by the optional &quot;accept&quot; model parameter.</p>
<p>If &quot;type&quot; is specified, the element name must also match the type.</p> <h3>find_element</h3>
<p>Parameters: &quot;( element_name , [ case =&gt; any ])&quot;</p>
<p>Returns $name if the class model has the element declared or if the element name is matched by the optional &quot;accept&quot; parameter.</p>
<p>If &quot;case&quot; is set to any, &quot;has_element&quot; returns the element name who match the passed name in a case-insensitive manner.</p>
<p>Returns empty if no matching element is found.</p> <h3>model_searcher</h3>
<p>Returns an object dedicated to search an element in the configuration model.</p>
<p>This method returns a Config::Model::SearchElement object. See Config::Model::SearchElement for details on how to handle a search.</p>
<p>This method is inherited from Config::Model::AnyThing.</p> <h3>element_model</h3>
<p>Parameters: &quot;( element_name )&quot;</p>
<p>Returns model of the element.</p> <h3>element_type</h3>
<p>Parameters: &quot;( element_name )&quot;</p>
<p>Returns the type (e.g. leaf, hash, list, checklist or node) of the element. Also returns the type of a potentially accepted element. Dies if the element is not known or cannot be accepted.</p> <h3>element_name</h3>
<p>Returns the element name that contain this object. Inherited from Config::Model::AnyThing</p> <h3>index_value</h3>
<p>See &quot;<b>index_value()</b>&quot; in Config::Model::AnyThing</p> <h3>parent</h3>
<p>See &quot;parent&quot; in Config::Model::AnyThing</p> <h3>root</h3>
<p>See &quot;root&quot; in Config::Model::AnyThing</p> <h3>location</h3>
<p>See &quot;location&quot; in Config::Model::AnyThing</p> <h3>backend_support_annotation</h3>
<p>Returns 1 if at least one of the backends attached to self or a parent node support to read and write annotations (aka comments) in the configuration file.</p> <h2>Element property management</h2> <h3>get_element_names</h3>
<p>Return all available element names, including the element that were accepted.</p>
<p>Optional parameters are:</p>
<ul> <li><b>all</b>: Boolean. When set return all element names, even the hidden ones and does not trigger warp mechanism. Defaults to 0. This option should be set to 1 when this method is needed to read configuration data from a backend.</li> <li><b>type</b>: Returns only element of requested type (e.g. &quot;list&quot;, &quot;hash&quot;, &quot;leaf&quot;,...). By default return elements of any type.</li> <li><b>cargo_type</b>: Returns only hash or list elements that contain the requested cargo type. E.g. if &quot;get_element_names&quot; is called with &quot;cargo_type =&gt; 'leaf'&quot;, then &quot;get_element_names&quot; returns hash or list elements that contain a leaf object.</li> <li><b>check</b>: &quot;yes&quot;, &quot;no&quot; or &quot;skip&quot;</li>
</ul>
<p>&quot;type&quot; and &quot;cargo_type&quot; parameters can be specified together. In this case, this method returns parameters that satisfy <b>both</b> conditions. I.e. with &quot;type =&gt;'hash', cargo_type =&gt; 'leaf'&quot;, this method returns only hash elements that contain leaf objects.</p>
<p>Returns a list in array context, and a string (e.g. &quot;join(' ',@array)&quot;) in scalar context.</p> <h3>children</h3>
<p>Like &quot;get_element_names&quot; without parameters. Returns the list of elements. This method is polymorphic for all non-leaf objects of the configuration tree.</p> <h3>next_element</h3>
<p>This method provides a way to iterate through the elements of a node. Mandatory parameter is &quot;name&quot;. Optional parameter: &quot;status&quot;.</p>
<p>Returns the next element name for status (default &quot;normal&quot;). Returns undef if no next element is available.</p> <h3>previous_element</h3>
<p>Parameters: &quot;( name =&gt; element_name )&quot;</p>
<p>This method provides a way to iterate through the elements of a node.</p>
<p>Returns the previous element name. Returns undef if no previous element is available.</p> <h3>get_element_property</h3>
<p>Parameters: &quot;( element =&gt; ..., property =&gt; ... )&quot;</p>
<p>Retrieve a property of an element.</p>
<p>I.e. for a model :</p>

<pre>  element    =&gt; [ X =&gt; { ... } ]
  status     =&gt; { X =&gt; 'deprecated' }
</pre>
<p>This call:</p>

<pre>  $node-&gt;get_element_property ( element =&gt; 'X', property =&gt; 'status' )
</pre>
<p>returns &quot;deprecated&quot;</p> <h3>set_element_property</h3>
<p>Parameters: &quot;( element =&gt; ..., property =&gt; ... )&quot;</p>
<p>Set a property of an element.</p> <h3>reset_element_property</h3>
<p>Parameters: &quot;( element =&gt; ... )&quot;</p>
<p>Reset a property of an element according to the original model.</p> <h2>Information management</h2> <h3>fetch_element</h3>
<p>Arguments: &quot;( name =&gt; .. , [ check =&gt; ..], [ autoadd =&gt; 1 ] )&quot;</p>
<p>Fetch and returns an element from a node if the class model has the element declared.</p>
<p>Also fetch and returns an element from a node if &quot;autoadd&quot; is 1 (i.e. by default) and the element name is matched by the optional &quot;accept&quot; model parameter.</p>
<p>&quot;check&quot; can be set to &quot;yes&quot;, &quot;no&quot; or &quot;skip&quot;. When &quot;check&quot; is &quot;no&quot; or &quot;skip&quot;, this method returns &quot;undef&quot; when the element is unknown, or 0 if the element is not available (hidden).</p>
<p>By default, &quot;accepted&quot; elements are automatically created. Set &quot;autoadd&quot; to 0 when this behavior is not wanted.</p> <h3>fetch_element_value</h3>
<p>Parameters: &quot;( name =&gt; ... [ check =&gt; ...] )&quot;</p>
<p>Fetch and returns the <i>value</i> of a leaf element from a node.</p> <h3>fetch_gist</h3>
<p>Return the gist of the node. See description of &quot;gist&quot; parameter above.</p> <h3>store_element_value</h3>
<p>Parameters: &quot;( name, value )&quot;</p>
<p>Store a <i>value</i> in a leaf element from a node.</p>
<p>Can be invoked with named parameters (name, value, check). E.g.</p>

<pre> ( name =&gt; 'foo', value =&gt; 'bar', check =&gt; 'skip' )
</pre> <h3>is_element_available</h3>
<p>Parameters: &quot;( name =&gt; ..., )&quot;</p>
<p>Returns 1 if the element &quot;name&quot; is available and if the element is not &quot;hidden&quot;. Returns 0 otherwise.</p>
<p>As a syntactic sugar, this method can be called with only one parameter:</p>

<pre>   is_element_available( 'element_name' ) ;
</pre> <h3>accept_element</h3>
<p>Parameters: &quot;( name )&quot;</p>
<p>Checks and returns the appropriate model of an acceptable element (i.e. declared as a model &quot;element&quot; or part of an &quot;accept&quot; declaration). Returns undef if the element cannot be accepted.</p> <h3>accept_regexp</h3>
<p>Parameters: &quot;( name )&quot;</p>
<p>Returns the list of regular expressions used to check for acceptable parameters. Useful for diagnostics.</p> <h3>element_exists</h3>
<p>Parameters: &quot;( element_name )&quot;</p>
<p>Returns 1 if the element is known in the model.</p> <h3>is_element_defined</h3>
<p>Parameters: &quot;( element_name )&quot;</p>
<p>Returns 1 if the element is defined.</p> <h3>grab</h3>
<p>See &quot;grab&quot;&quot; in Config::Model::Role::Grab.</p> <h3>grab_value</h3>
<p>See &quot;grab_value&quot;&quot; in Config::Model::Role::Grab.</p> <h3>grab_root</h3>
<p>See &quot;grab_root&quot; in Config::Model::Role::Grab.</p> <h3>get</h3>
<p>Parameters: &quot;( path =&gt; ..., mode =&gt; ... , check =&gt; ... , get_obj =&gt; 1|0, autoadd =&gt; 1|0)&quot;</p>
<p>Get a value from a directory like path. If &quot;get_obj&quot; is 1, &quot;get&quot; returns a leaf object instead of returning its value.</p> <h3>set</h3>
<p>Parameters: &quot;( path , value)&quot;</p>
<p>Set a value from a directory like path.</p> <h2>Validation</h2> <h3>deep_check</h3>
<p>Scan the tree and deep check on all elements that support this. Currently only hash or list element have this feature.</p> <h2>data modification</h2> <h3>migrate</h3>
<p>Force a read of the configuration and perform all changes regarding deprecated elements or values. Return 1 if data needs to be saved.</p> <h3>apply_fixes</h3>
<p>Parameters: &quot;[ Perl regexp filter ]&quot;</p>
<p>Scan the tree from this node and apply fixes that are attached to warning specifications. See &quot;warn_if_match&quot; or &quot;warn_unless_match&quot; in &quot;&quot; in Config::Model::Value. Return $self since v2.151.</p>
<p>Optional filter parameter limits the fix application to elements whose name matches the filter.</p>
<p>For instance, using dpkg-control model, the following call apply fixes on &quot;Build-Depends&quot; and &quot;Build-Depend-Indep&quot; elements:</p>

<pre>  apply_fixes('Build')
</pre> <h3>load</h3>
<p>Parameters: &quot;( steps =&gt; string [ ... ])&quot;</p>
<p>Load configuration data from the string into the node and its siblings.</p>
<p>This string follows the syntax defined in Config::Model::Loader. See &quot;load&quot; in Config::Model::Loader for details on parameters.</p>
<p>This method can also be called with a single parameter:</p>

<pre>  $node-&gt;load(&quot;some data:to be=loaded&quot;);
</pre> <h3>load_data</h3>
<p>Parameters: &quot;( data =&gt; hash_ref, [ check =&gt; $check, ... ])&quot;</p>
<p>Load configuration data with a hash ref. The hash ref key must match the available elements of the node (or accepted element). The hash ref structure must match the structure of the configuration model.</p>
<p>Use &quot;check =&gt; skip&quot; to make data loading more tolerant: bad data are discarded.</p>
<p>&quot;load_data&quot; can be called with a single hash ref parameter.</p>
<p>Returns 1 if some data were saved (instead of skipped).</p> <h3>needs_save</h3>
<p>return 1 if one of the elements of the node's sub-tree has been modified.</p> <h2>Serialization</h2> <h3>dump_tree</h3>
<p>Dumps the configuration data of the node and its siblings into a string. See &quot;dump_tree&quot; in Config::Model::Dumper for parameter details.</p>
<p>This string follows the syntax defined in Config::Model::Loader. The string produced by &quot;dump_tree&quot; can be passed to &quot;load&quot;.</p> <h3>describe</h3>
<p>Parameters: &quot;( [ element =&gt; ... ] )&quot;</p>
<p>Provides a description of the node elements or of one element.</p> <h3>report</h3>
<p>Provides a text report on the content of the configuration below this node.</p> <h3>audit</h3>
<p>Provides a text audit on the content of the configuration below this node. This audit shows only value different from their default value.</p> <h3>copy_from</h3>
<p>Parameters: &quot;( from =&gt; another_node_object, [ check =&gt; ... ] )&quot;</p>
<p>Copy configuration data from another node into this node and its siblings. The copy can be made in a <i>tolerant</i> mode where invalid data is discarded with &quot;check =&gt; skip&quot;. This method can be called with a single argument: copy_from($another_node)</p> <h2>Help management</h2> <h3>get_help</h3>
<p>Parameters: &quot;( [ [ description | summary ] =&gt; element_name ] )&quot;</p>
<p>If called without element, returns the description of the class (Stored in &quot;class_description&quot; attribute of a node declaration).</p>
<p>If called with an element name, returns the description of the element (Stored in &quot;description&quot; attribute of a node declaration).</p>
<p>If called with 2 argument, either return the &quot;summary&quot; or the &quot;description&quot; of the element.</p>
<p>Returns an empty string if no description was found.</p> <h3>get_info</h3>
<p>Returns a list of information related to the node. See &quot;get_info&quot; in Config::Model::Value for more details.</p> <h3>tree_searcher</h3>
<p>Parameters: &quot;( type =&gt; ... )&quot;</p>
<p>Returns an object able to search the configuration tree. Parameters are :</p>
<dl> 
<dt>type</dt> 
<dd>Where to perform the search. It can be &quot;element&quot;, &quot;value&quot;, &quot;key&quot;, &quot;summary&quot;, &quot;description&quot;, &quot;help&quot; or &quot;all&quot;.</dd>
</dl>
<p>Then, &quot;search&quot; method must then be called on the object returned by &quot;tree_searcher&quot;.</p>
<p>Returns a Config::Model::TreeSearcher object.</p> <h3>Lazy load of node data</h3>
<p>As configuration model are getting bigger, the load time of a tree gets longer. The Config::Model::BackendMgr class provides a way to load the configuration information only when needed.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Instance, Config::Model::HashId, Config::Model::ListId, Config::Model::CheckList, Config::Model::WarpedNode, Config::Model::Value</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

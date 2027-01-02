---
title: "Config::Model::AnyId(3)"
name: "config-model-anyid"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-anyid/"
description: "Config::Model::AnyId – Base class for hash or list element"
---

<p>Config::Model::AnyId – Base class for hash or list element</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model;
 # define configuration tree object
 my $model = Config::Model-&gt;new;
 $model-&gt;create_config_class(
    name    =&gt; "Foo",
    element =&gt; [
        foo =&gt; {
            type       =&gt; 'leaf',
            value_type =&gt; 'string'
        },
        bar =&gt; '*foo',
    ]
 );
 $model-&gt;create_config_class(
    name    =&gt; "MyClass",
    element =&gt; [
        plain_hash =&gt; {
            type       =&gt; 'hash',
            index_type =&gt; 'string',
            cargo      =&gt; {
                type       =&gt; 'leaf',
                value_type =&gt; 'string',
            },
        },
        bounded_hash =&gt; {
            type       =&gt; 'hash',      # hash id
            index_type =&gt; 'integer',
            # hash boundaries
            min_index =&gt; 1,
            max_index =&gt; 123,
            max_nb =&gt; 2,
            # specify cargo held by hash
            cargo =&gt; {
                type       =&gt; 'leaf',
                value_type =&gt; 'string'
            },
        },
        bounded_list =&gt; {
            type =&gt; 'list',    # list id
            max_index =&gt; 123,
            cargo     =&gt; {
                type       =&gt; 'leaf',
                value_type =&gt; 'string'
            },
        },
        hash_of_nodes =&gt; {
            type       =&gt; 'hash',     # hash id
            index_type =&gt; 'string',
            cargo      =&gt; {
                type              =&gt; 'node',
                config_class_name =&gt; 'Foo'
            },
        },
    ],
 );
 my $inst = $model-&gt;instance( root_class_name =&gt; 'MyClass' );
 my $root = $inst-&gt;config_root;
 # put data
 my $steps = 'plain_hash:foo=boo bounded_list=foo,bar,baz
   bounded_hash:3=foo bounded_hash:30=baz
   hash_of_nodes:"foo node" foo="in foo node" -
   hash_of_nodes:"bar node" bar="in bar node" ';
 $root-&gt;load( steps =&gt; $steps );
 # dump resulting tree
 print $root-&gt;dump_tree;</code></pre><h2>DESCRIPTION</h2>
<p>This class provides hash or list elements for a Config::Model::Node.</p>
<p>The hash index can either be en enumerated type, a boolean, an integer or a string.</p> <h2>CONSTRUCTOR</h2>
<p>AnyId object should not be created directly.</p> <h2>Hash or list model declaration</h2>
<p>A hash or list element must be declared with the following parameters:</p>
<dl> 
<dt>type</dt> 
<dd>Mandatory element type. Must be &quot;hash&quot; or &quot;list&quot; to have a collection element. The actual element type must be specified by &quot;cargo =&gt; type&quot;.</dd> 
<dt>index_type</dt> 
<dd>Either &quot;integer&quot; or &quot;string&quot;. Mandatory for hash.</dd> 
<dt>ordered</dt> 
<dd>Whether to keep the order of the hash keys (default no). (a bit like Tie::IxHash). The hash keys are ordered along their creation. The order can be modified with swap, move_up or move_down.</dd> 
<dt>duplicates</dt> 
<dd>Specify the policy regarding duplicated values stored in the list or as hash values (valid only when cargo type is &quot;leaf&quot;). The policy can be &quot;allow&quot; (default), &quot;suppress&quot;, &quot;warn&quot; (which offers the possibility to apply a fix), &quot;forbid&quot;. Note that duplicates <i>check cannot be</i> <i>performed when the duplicated value is stored</i>: this happens outside of this object. Duplicates can be check only after when the value is read.</dd> 
<dt>write_empty_value</dt> 
<dd>By default, hash entries without data are not saved in configuration files. Without data means the cargo of the hash key is empty: either its value is undef or all the values of the contained node are also empty. <p>Set this parameter to 1 if the key must be saved in the configuration file even if the hash contains no value for that key.</p> <p>Note that writing hash entries without value may not be supported by all backends. Use with care. Supported only for hash elements.</p> </dd> 
<dt>cargo</dt> 
<dd>Hash ref specifying the cargo held by the hash of list. This has must contain:</dd>
</dl> <dl> 
<dt>type</dt> 
<dd>Can be &quot;node&quot; or &quot;leaf&quot; (default).</dd> 
<dt>config_class_name</dt> 
<dd>Specifies the type of configuration object held in the hash. Only valid when &quot;cargo&quot; &quot;type&quot; is &quot;node&quot;.</dd> 
<dt>&lt;other&gt;</dt> 
<dd>Constructor arguments passed to the cargo object. See Config::Model::Node when &quot;cargo-&gt;type&quot; is &quot;node&quot;. See Config::Model::Value when &quot;cargo-&gt;type&quot; is &quot;leaf&quot;.</dd>
</dl> 
<dl> 
<dt>min_index</dt> 
<dd>Specify the minimum value (optional, only for hash and for integer index)</dd> 
<dt>max_index</dt> 
<dd>Specify the maximum value (optional, only for list or for hash with integer index)</dd> 
<dt>max_nb</dt> 
<dd>Specify the maximum number of indexes. (hash only, optional, may also be used with string index type)</dd> 
<dt>default_keys</dt> 
<dd>When set, the default parameter (or set of parameters) are used as default keys hashes and created automatically when the &quot;keys&quot; or &quot;exists&quot; functions are used on an <i>empty</i> hash. <p>You can use &quot;default_keys =&gt; 'foo'&quot;, or &quot;default_keys =&gt; ['foo', 'bar']&quot;.</p> </dd> 
<dt>default_with_init</dt> 
<dd>To perform special set-up on children nodes you can also use  <pre>   default_with_init =&gt;  {
      foo =&gt; 'X=Av Y=Bv',
      bar =&gt; 'Y=Av Z=Cv'
   }
    </pre> <p>When the hash contains leaves, you can also use:</p>  <pre>   default_with_init =&gt; {
       def_1 =&gt; 'def_1 stuff',
       def_2 =&gt; 'def_2 stuff'
   }
    </pre> <p>With a list, you must use numeric keys:</p>  <pre>   default_with_init =&gt; {
       0 =&gt; 'def_1 stuff',
       1 =&gt; 'def_2 stuff'
   },
    </pre> </dd> 
<dt>migrate_keys_from</dt> 
<dd>Specifies that the keys of the hash are copied from another hash in the configuration tree only when the hash is read for the first time after initial load (i.e. once the configuration files are completely read).  <pre>   migrate_keys_from =&gt; '- another_hash'
    </pre> </dd> 
<dt>migrate_values_from</dt> 
<dd>Specifies that the values of the hash (or list) are copied from another hash (or list) in the configuration tree only when the hash (or list) is read for the first time after initial load (i.e. once the configuration files are completely read).  <pre>   migrate_values_from =&gt; '- another_hash_or_list'
    </pre> </dd> 
<dt>follow_keys_from</dt> 
<dd>Specifies that the keys of the hash follow the keys of another hash in the configuration tree. In other words, the created hash always has the same keys as the other hash.  <pre>   follow_keys_from =&gt; '- another_hash'
    </pre> </dd> 
<dt>allow_keys</dt> 
<dd>Specifies authorized keys:  <pre>  allow_keys =&gt; ['foo','bar','baz']
    </pre> </dd> 
<dt>allow_keys_from</dt> 
<dd>A bit like the &quot;follow_keys_from&quot; parameters. Except that the hash pointed to by &quot;allow_keys_from&quot; specified the authorized keys for this hash.  <pre>  allow_keys_from =&gt; '- another_hash'
    </pre> </dd> 
<dt>allow_keys_matching</dt> 
<dd>Keys must match the specified regular expression. For instance:  <pre>  allow_keys_matching =&gt; '^foo\d\d$'
    </pre> </dd> 
<dt>auto_create_keys</dt> 
<dd>When set, the default parameter (or set of parameters) are used as keys hashes and created automatically. (valid only for hash elements) <p>Called with &quot;auto_create_keys =&gt; ['foo']&quot;, or &quot;auto_create_keys =&gt; ['foo', 'bar']&quot;.</p> </dd> 
<dt>warn_if_key_match</dt> 
<dd>Issue a warning if the key matches the specified regular expression</dd> 
<dt>warn_unless_key_match</dt> 
<dd>Issue a warning unless the key matches the specified regular expression</dd> 
<dt>auto_create_ids</dt> 
<dd>Specifies the number of elements to create automatically. E.g. &quot;auto_create_ids =&gt; 4&quot; initializes the list with 4 undef elements. (valid only for list elements)</dd> 
<dt>convert =&gt; [uc | lc ]</dt> 
<dd>The hash key are converted to uppercase (uc) or lowercase (lc).</dd> 
<dt>warp</dt> 
<dd>See &quot;Warp: dynamic value configuration&quot; below.</dd>
</dl> <h2>Warp: dynamic value configuration</h2>
<p>The Warp functionality enables an HashId or ListId object to change its default settings (e.g. &quot;min_index&quot;, &quot;max_index&quot; or &quot;max_nb&quot; parameters) dynamically according to the value of another &quot;Value&quot; object. (See Config::Model::Warper for explanation on warp mechanism)</p>
<p>For instance, with this model:</p>

<pre> $model -&gt;create_config_class (
   name =&gt; 'Root',
   element =&gt; [
     macro =&gt; {
       type =&gt; 'leaf',
       value_type =&gt; 'enum',
       name       =&gt; 'macro',
       choice     =&gt; [qw/A B C/]
     },
     warped_hash =&gt; {
       type =&gt; 'hash',
       index_type =&gt; 'integer',
       max_nb     =&gt; 3,
       warp =&gt; {
         follow =&gt; {
           macro =&gt; '- macro'
         },
         rules =&gt; [
           {
             apply =&gt; { max_nb =&gt; 2 },
             when =&gt; '$macro eq &quot;B&quot;'
           },
           {
             apply =&gt; { max_nb =&gt; 1 },
             when =&gt; '$macro eq &quot;A&quot;'
           }
         ]
       },
       cargo =&gt; {
         type =&gt; 'node',
         config_class_name =&gt; 'Dummy'
       }
     },
   ]
 );
</pre>
<p>Setting &quot;macro&quot; to &quot;A&quot; means that &quot;warped_hash&quot; can only accept one &quot;Dummy&quot; class item .</p>
<p>Setting &quot;macro&quot; to &quot;B&quot; means that &quot;warped_hash&quot; accepts two &quot;Dummy&quot; class items.</p>
<p>Like other warped class, a HashId or ListId can have multiple warp masters (See &quot;Warp follow argument&quot; in Config::Model::Warper:</p>

<pre>  warp =&gt; {
    follow =&gt; {
      m1 =&gt; '- macro1',
      m2 =&gt; '- macro2'
    },
    rules =&gt; [
      {
        apply =&gt; { max_nb =&gt; 1 },
        when =&gt; '$m1 eq &quot;A&quot; and $m2 eq &quot;A2&quot;'
      },
      {
        apply =&gt; { max_nb =&gt; 2 },
        when =&gt; '$m1 eq &quot;A&quot; and $m2 eq &quot;B2&quot;'
      }
    ]
  },
</pre> <h3>Warp and auto_create_ids or auto_create_keys</h3>
<p>When a warp is applied with &quot;auto_create_keys&quot; or &quot;auto_create_ids&quot; parameter, the auto_created items are created if they are not already present. But this warp never removes items that were previously auto created.</p>
<p>For instance, when a tied hash is created with &quot;auto_create =&gt; [a,b,c]&quot;, the hash contains &quot;(a,b,c)&quot;.</p>
<p>Then, once a warp with &quot;auto_create_keys =&gt; [c,d,e]&quot; is applied, the hash then contains &quot;(a,b,c,d,e)&quot;. The items created by the first auto_create_keys are not removed.</p> <h3>Warp and max_nb</h3>
<p>When a warp is applied, the items that do not fit the constraint (e.g. min_index, max_index) are removed.</p>
<p>For the max_nb constraint, an exception is raised if a warp leads to a number of items greater than the max_nb constraint.</p> <h2>Content check</h2>
<p>By default, this class provides an optional content check that checks for duplicated values (when &quot;duplicates&quot; parameter is set).</p>
<p>Derived classes can register more global checker with the following method.</p> <h3>add_check_content</h3>
<p>This method expects a sub ref with signature &quot;( $error, $warn, $apply_fix )&quot;. Where $error and $warn are array ref. You can push error or warning messages there. $apply_fix is a boolean. When set to 1, the passed method can fix the warning or the error.</p>
<p>Example:</p>

<pre> package MyId;
 use Mouse;
 extends qw/Config::Model::HashId/;
 use Scalar::Util qw/weaken/;
 sub my_check ($self, $error, $warn, $apply_fix) {
     # check =&gt; 'no' is required to avoid deep recursion
     my @values = $self-&gt;fetch_all_values(check =&gt; 'no');
     return if $my_condition; # up to you
     if ($apply_fix) {
         $self-&gt;fix_this(); # to be defined by you
     }
     else {
         push $warn-&gt;@*, &quot;this data needs to be fixed because bla bla bla.&quot;;
         $self-&gt;inc_fixes;
     }
     return;
 }
 sub BUILD ($self, $) {
    # $self to avoid memory cycles.
    weaken($self);
    $self-&gt; add_check_content( sub { $self-&gt;my_check(@_);} )
 }
</pre> <h2>Introspection methods</h2>
<p>The following methods returns the current value stored in the Id object (as declared in the model unless they were warped):</p>
<dl> 
<dt>min_index</dt> 
 
<dt>max_index</dt> 
 
<dt>max_nb</dt> 
 
<dt>index_type</dt> 
 
<dt>default_keys</dt> 
 
<dt>default_with_init</dt> 
 
<dt>follow_keys_from</dt> 
 
<dt>auto_create_ids</dt> 
 
<dt>auto_create_keys</dt> 
 
<dt>ordered</dt> 
 
<dt>morph</dt> 
 
<dt>config_model</dt> 

</dl> <h3>get_cargo_type</h3>
<p>Returns the object type contained by the hash or list (i.e. returns &quot;cargo -&gt; type&quot;).</p> <h3>get_cargo_info</h3>
<p>Parameters: &quot;( &lt; what &gt; )&quot;</p>
<p>Returns more info on the cargo contained by the hash or list. &quot;what&quot; may be &quot;value_type&quot; or any other cargo info stored in the model. Returns undef if the requested info is not provided in the model.</p> <h3>get_default_keys</h3>
<p>Returns a list (or a list ref) of the current default keys. These keys can be set by the &quot;default_keys&quot; or &quot;default_with_init&quot; parameters or by the other hash pointed by &quot;follow_keys_from&quot; parameter.</p> <h3>name</h3>
<p>Returns the object name. The name finishes with ' id'.</p> <h3>config_class_name</h3>
<p>Returns the config_class_name of collected elements. Valid only for collection of nodes.</p>
<p>This method returns undef if &quot;cargo&quot; &quot;type&quot; is not &quot;node&quot;.</p> <h3>has_fixes</h3>
<p>Returns the number of fixes that can be applied to the current value.</p> <h2>Information management</h2> <h3>fetch_with_id</h3>
<p>Parameters: &quot;( index =&gt; $idx , [ check =&gt; 'no' ])&quot;</p>
<p>Fetch the collected element held by the hash or list. Index check is 'yes' by default. Can be called with one parameter which is used as index.</p> <h3>get</h3>
<p>Get a value from a directory like path. Parameters are:</p>
<dl> 
<dt>path</dt> 
<dd>Poor man's version of XPath style path. This string is in the form:  <pre> /foo/bar/4
    </pre> <p>Each word between the '/' is either an element name or a hash key or a list index.</p> </dd> 
<dt>mode</dt> 
<dd>Either &quot;default&quot;, &quot;custom&quot;, &quot;user&quot;,... See &quot;mode&quot; parameter in &lt;Config::Model::Value/&quot;fetch( ... )&quot;&gt;</dd> 
<dt>check</dt> 
<dd>Either &quot;skip&quot;, &quot;no&quot;</dd> 
<dt>get_obj</dt> 
<dd>If the path leads to a leaf, this parameter tell whether to return the stored value or the value object.</dd> 
<dt>autoadd</dt> 
<dd>Whether to create missing keys</dd> 
<dt>dir_char_mockup</dt> 
<dd>When the hash key used contains '/', (for instance a directory value), the key cannot be used as is with this method. Because '/' is already used to separate configuration items (this is also important with Config::Model::FuseUI). This parameter specifies how the forbidden '/' char is shown in the path. Default is &quot;&lt;slash&gt;&quot;</dd>
</dl> <h3>set</h3>
<p>Parameters: &quot;( path, value )&quot;</p>
<p>Set a value with a directory like path.</p> <h3>copy</h3>
<p>Parameters: &quot;( from_index, to_index )&quot;</p>
<p>Deep copy an element within the hash or list. If the element contained by the hash or list is a node, all configuration information is copied from one node to another.</p> <h3>fetch_all</h3>
<p>Returns an array containing all elements held by the hash or list.</p> <h3>fetch_size</h3>
<p>Return the number of elements of the array or the number of keys of the hash. (from v2.157)</p> <h3>fetch_value</h3>
<p>Parameters: &quot;( idx =&gt; ..., mode =&gt; ..., check =&gt; ...)&quot;</p>
<p>Returns the value held by the &quot;idx&quot; element of the hash or list. This method is only valid for hash or list containing leaves.</p>
<p>See fetch_all_values for &quot;mode&quot; argument documentation and &quot;fetch&quot; in Config::Model::Value for &quot;check&quot; argument documentation.</p> <h3>fetch_summary</h3>
<p>Arguments: &quot;( idx =&gt; ..., mode =&gt; ..., check =&gt; ...)&quot;</p>
<p>Like &quot;fetch_value&quot;, but returns a truncated value when the value is a string or uniline that is too long to be displayed.</p> <h3>fetch_all_values</h3>
<p>Parameters: &quot;( mode =&gt; ..., check =&gt; ...)&quot;</p>
<p>Returns an array containing all defined values held by the hash or list. (undefined values are simply discarded). This method is only valid for hash or list containing leaves.</p>
<p>With &quot;mode&quot; parameter, this method returns either:</p>
<dl> 
<dt>custom</dt> 
<dd>The value entered by the user</dd> 
<dt>preset</dt> 
<dd>The value entered in preset mode</dd> 
<dt>standard</dt> 
<dd>The value entered in preset mode or checked by default.</dd> 
<dt>default</dt> 
<dd>The default value (defined by the configuration model)</dd>
</dl>
<p>See &quot;fetch&quot; in Config::Model::Value for &quot;check&quot; argument documentation.</p> <h3>fetch</h3>
<p>Similar to &quot;fetch_all_values&quot;, with the same parameters, Returns the result as a string with comma separated list values.</p> <h3>fetch_all_indexes</h3>
<p>Returns an array containing all indexes of the hash or list. Hash keys are sorted alphabetically, except for ordered hashed.</p> <h3>children</h3>
<p>Like fetch_all_indexes. This method is polymorphic for all non-leaf objects of the configuration tree.</p> <h3>defined</h3>
<p>Parameters: &quot;( index )&quot;</p>
<p>Returns true if the value held at &quot;index&quot; is defined.</p> <h3>exists</h3>
<p>Parameters: &quot;( index )&quot;</p>
<p>Returns true if the value held at &quot;index&quot; exists (i.e the key exists but the value may be undefined). This method may not make sense for list element.</p> <h3>has_data</h3>
<p>Return true if the array or hash is not empty.</p> <h3>delete</h3>
<p>Parameters: &quot;( index )&quot;</p>
<p>Delete the &quot;index&quot;ed value</p> <h3>clear</h3>
<p>Delete all values (also delete underlying value or node objects).</p> <h3>clear_values</h3>
<p>Delete all values (without deleting underlying value objects).</p> <h3>warning_msg</h3>
<p>Parameters: &quot;( [index] )&quot;</p>
<p>With an index parameter, this function returns warnings concerning this index. For instance a warning about index greater than max_nb.</p>
<p>Without parameter, returns a string containing warnings about the content of a hash or list. For instance a missing value is a list.</p>
<p>Return an empty string if no warnings are found.</p> <h3>has_warning</h3>
<p>Returns the current number of warning.</p> <h3>error_msg</h3>
<p>Returns the error messages of this object (if any)</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, ddumont [AT] cpan [DOT] org</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Instance, Config::Model::Node, Config::Model::WarpedNode, Config::Model::HashId, Config::Model::ListId, Config::Model::CheckList, Config::Model::Value</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

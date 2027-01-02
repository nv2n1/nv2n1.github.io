---
title: "Config::Model::WarpedNode(3)"
name: "config-model-warpednode"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-warpednode/"
description: "Config::Model::WarpedNode – Node that change config class properties"
---

<p>Config::Model::WarpedNode – Node that change config class properties</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model;
 my $model = Config::Model-&gt;new;
 foreach (qw/X Y/) {
    $model-&gt;create_config_class(
        name    =&gt; "Class$_",
        element =&gt; [ foo =&gt; {qw/type leaf value_type string/} ]
    );
 }
 $model-&gt;create_config_class(
    name =&gt; "MyClass",
    element =&gt; [
        master_switch =&gt; {
            type       =&gt; 'leaf',
            value_type =&gt; 'enum',
            choice     =&gt; [qw/cX cY/]
        },
        'a_warped_node' =&gt; {
            type   =&gt; 'warped_node',
            warp =&gt; {
               follow =&gt; { ms =&gt; '! master_switch' },
               rules  =&gt; [
                   '$ms eq "cX"' =&gt; { config_class_name =&gt; 'ClassX' },
                   '$ms eq "cY"' =&gt; { config_class_name =&gt; 'ClassY' },
               ]
            }
        },
    ],
 );
 my $inst = $model-&gt;instance(root_class_name =&gt; 'MyClass' );
 my $root = $inst-&gt;config_root ;
 print "Visible elements: ",join(' ',$root-&gt;get_element_name),"\n" ;
 # Visible elements: master_switch
 $root-&gt;load( steps =&gt; 'master_switch=cX' );
 print "Visible elements: ",join(' ',$root-&gt;get_element_name),"\n" ;
 # Visible elements: master_switch a_warped_node
 my $node = $root-&gt;grab('a_warped_node') ;
 print "a_warped_node class: ",$node-&gt;config_class_name,"\n" ;
 # a_warped_node class: ClassX
 $root-&gt;load( steps =&gt; 'master_switch=cY' );
 print "a_warped_node class: ",$node-&gt;config_class_name,"\n" ;
 # a_warped_node class: ClassY</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a way to change dynamically the configuration class (or some other properties) of a node. The changes are done according to the model declaration.</p>
<p>This declaration specifies one (or several) leaf in the configuration tree that triggers the actual property change of the warped node. This leaf is also referred as <i>warp master</i>.</p>
<p>When the warp master(s) value(s) changes, &quot;WarpedNode&quot; creates an instance of the new class required by the warp master.</p>
<p>If the morph parameter is set, the values held by the old object are (if possible) copied to the new instance of the object using copy_from method.</p>
<p>Warped node can alter the following properties:</p>

<pre> config_class_name
 level
</pre> <h2>Constructor</h2>
<p>&quot;WarpedNode&quot; should not be created directly.</p> <h2>Warped node model declaration</h2> <h3>Parameter overview</h3>
<p>A warped node must be declared with the following parameters:</p>
<dl> 
<dt>type</dt> 
<dd>Always set to &quot;warped_node&quot;.</dd> 
<dt>follow</dt> 
<dd>Grab string leading to the &quot;Config::Model::Value&quot; warp master. See &quot;Warp follow argument&quot; in Config::Model::Warper for details.</dd> 
<dt>morph</dt> 
<dd>boolean. If 1, &quot;WarpedNode&quot; tries to recursively copy the value from the old object to the new object using copy_from method. When a copy is not possible, undef values are assigned to object elements.</dd> 
<dt>rules</dt> 
<dd>Hash or array ref that specify the property change rules according to the warp master(s) value(s). See &quot;Warp rules argument&quot; in Config::Model::Warper for details on how to specify the warp master values (or combination of values).</dd>
</dl> <h3>Effect declaration</h3>
<p>For a warped node, the effects are declared with these parameters:</p>
<dl> 
<dt><b>config_class_name</b></dt> 
<dd>When requested by the warp master,the &quot;WarpedNode&quot; creates a new object of the type specified by this parameter:  <pre>  XZ =&gt; { config_class_name =&gt; 'SlaveZ' }
    </pre> <p>Instead of a string, you can an array ref which contains the class name and constructor arguments :</p>  <pre>  XY  =&gt; { config_class_name =&gt; ['SlaveY', foo =&gt; 'bar' ], },
    </pre> </dd> 
<dt><b>class</b></dt> 
<dd>Specify a Perl class to implement the above config class. This Perl Class <b>must</b> inherit Config::Model::Node.</dd>
</dl> <h2>Forwarded methods</h2>
<p>The following methods are forwarded to contained node:</p>
<p>fetch_element config_class_name get_element_name has_element is_element_available element_type load fetch_element_value get_type get_cargo_type describe</p> <h2>Methods</h2> <h3>name</h3>
<p>Return the name of the node (even if warped out).</p> <h3>is_accessible</h3>
<p>Returns true if the node hidden behind this warped node is accessible, i.e. the warp master have values so a node was warped in.</p> <h3>get_actual_node</h3>
<p>Returns the node object hidden behind the warped node. Croaks if the node is not accessible.</p> <h3>load_data</h3>
<p>Parameters: &quot;( hash_ref )&quot;</p>
<p>Load configuration data with a hash ref. The hash ref key must match the available elements of the node carried by the warped node.</p> <h2>EXAMPLE</h2>
<pre> $model -&gt;create_config_class
  (
   element =&gt;
    [
     tree_macro =&gt; {
       type =&gt; 'leaf',
       value_type =&gt; 'enum',
       choice     =&gt; [qw/XX XY XZ ZZ/]
     },
     bar =&gt;  {
       'type' =&gt; 'warped_node'
       'morph' =&gt; 1,
       'follow' =&gt; {
         'f1' =&gt; '! tree_macro'
       },
       'rules' =&gt; [
         {
           'when' =&gt; '$f1 eq \'XX\'',
           'apply' =&gt; {'config_class_name' =&gt; ['ClassX', 'foo', 'bar']}
         },
         {
           'when' =&gt; '$f1 eq \'XY\''
           'apply' =&gt; {'config_class_name' =&gt; 'ClassY'},
         },
         {
           'when' =&gt; '$f1 eq \'XZ\''
           'apply' =&gt; {'config_class_name' =&gt; 'ClassZ'},
         }
       ],
     }
    ]
  );
</pre>
<p>In the example above we see that:</p>
<ul> <li>The 'bar' slot can refer to a &quot;ClassX&quot;, &quot;ClassZ&quot; or &quot;ClassY&quot; object.</li> <li>The warper object is the &quot;tree_macro&quot; attribute of the root of the object tree.</li> <li>When &quot;tree_macro&quot; is set to &quot;ZZ&quot;, &quot;bar&quot; is not available. Trying to access &quot;bar&quot; raises an exception.</li> <li>When &quot;tree_macro&quot; is changed from &quot;ZZ&quot; to &quot;XX&quot;, &quot;bar&quot; refers to a brand new &quot;ClassX&quot; object constructed with &quot;ClassX-&gt;new(foo =&gt; 'bar')&quot;</li> <li>Then, if &quot;tree_macro&quot; is changed from &quot;XX&quot; to &quot;XY&quot;, &quot;bar&quot; refers to a brand new &quot;ClassY&quot; object. But in this case, the object is initialized with most if not all the attributes of &quot;ClassX&quot;. This copy is done whenever &quot;tree_macro&quot; is changed.</li>
</ul> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model::Instance, Config::Model, Config::Model::HashId, Config::Model::ListId, Config::Model::AnyThing, Config::Model::Warper, Config::Model::WarpedNode, Config::Model::Value</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

---
title: "Config::Model::SimpleUI(3)"
name: "config-model-simpleui"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-simpleui/"
description: "Config::Model::SimpleUI – Simple interface for Config::Model"
---

<p>Config::Model::SimpleUI – Simple interface for Config::Model</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model;
 use Config::Model::SimpleUI ;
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
 $model -&gt;create_config_class (
    name =&gt; "MyClass",
    element =&gt; [
        foo =&gt; {
            type       =&gt; 'leaf',
            value_type =&gt; 'string'
        },
        bar =&gt; '*foo',
        hash_of_nodes =&gt; {
            type       =&gt; 'hash',     # hash id
            index_type =&gt; 'string',
            cargo      =&gt; {
                type              =&gt; 'node',
                config_class_name =&gt; 'Foo'
            },
        },
    ],
 ) ;
 my $inst = $model-&gt;instance(root_class_name =&gt; 'MyClass' );
 my $root = $inst-&gt;config_root ;
 # put data
 my $steps = 'foo=FOO hash_of_nodes:fr foo=bonjour -
   hash_of_nodes:en foo=hello ';
 $root-&gt;load( steps =&gt; $steps );
 my $ui = Config::Model::SimpleUI-&gt;new(
    root =&gt; $root ,
    title =&gt; 'My class ui',
    prompt =&gt; 'class ui',
 );
 # engage in user interaction
 $ui -&gt; run_loop ;
 print $root-&gt;dump_tree ;</code></pre><p>Once the synopsis above has been saved in "my_test.pl", you can do:</p><pre><code> $ perl my_test.pl
 class ui:$ ls
 foo  bar  hash_of_nodes
 class ui:$ ll hash_of_nodes
 name         value        type         comment
 hash_of_nodes &lt;Foo&gt;        node hash    keys: "en" "fr"
 class ui:$ cd hash_of_nodes:en
 class ui: hash_of_nodes:en $ ll
 name         value        type         comment
 foo          hello        string
 bar          [undef]      string
 class ui: hash_of_nodes:en $ set bar=bonjour
 class ui: hash_of_nodes:en $  ll
 name         value        type         comment
 foo          hello        string
 bar          bonjour      string
 class ui: hash_of_nodes:en $ ^D</code></pre><p>At the end, the test script dumps the configuration tree. The modified "bar" value can be found in there:</p><pre><code> foo=FOO
 hash_of_nodes:en
   foo=hello
   bar=bonjour -
 hash_of_nodes:fr
   foo=bonjour - -</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a pure ASCII user interface using STDIN and STDOUT.</p> <h2>USER COMMAND SYNTAX</h2>
<dl> 
<dt>cd ...</dt> 
<dd>Jump into node or value element. You can use &quot;cd &lt;element&gt;&quot;, &quot;cd &lt;elt:key&gt;&quot; or &quot;cd -&quot; to go up one node or &quot;cd !&quot; to go to configuration root.</dd> 
<dt>set elt=value</dt> 
<dd>Set a leaf value.</dd> 
<dt>set elt:key=value</dt> 
<dd>Set a leaf value locate in a hash or list element.</dd> 
<dt>clear elt</dt> 
<dd>Clear leaf value (set to &quot;undef&quot;) or removed all elements of hash or list.</dd> 
<dt>delete elt</dt> 
<dd>Delete leaf value.</dd> 
<dt>delete elt:key</dt> 
<dd>Delete a list or hash element</dd> 
<dt>display node_name elt:key</dt> 
<dd>Display a value</dd> 
<dt>ls [path] [ pattern ]</dt> 
<dd>Show elements of current node or of a node pointed by path. Elements can be filtered with a shell pattern. See inline help for more details.</dd> 
<dt>ll [-nz] [-v] [ pattern ... ]</dt> 
<dd>Describe elements of current node. Can be used with shell patterns or element names. Skip empty element with &quot;-nz&quot; option. Display more information with &quot;-v&quot; option</dd> 
<dt>tree [path]</dt> 
<dd>Show configuration tree from current node or of a node pointed by path.</dd> 
<dt>info [path]</dt> 
<dd>Show debug information on current node or on the element pointed by path. The debug information may show model parametersm default or computed values.</dd> 
<dt>help</dt> 
<dd>Show available commands.</dd> 
<dt>desc[ription]</dt> 
<dd>Show class description of current node.</dd> 
<dt>desc(elt)</dt> 
<dd>Show description of element from current node.</dd> 
<dt>desc(value)</dt> 
<dd>Show effect of value (for enum)</dd> 
<dt>changes</dt> 
<dd>Show unsaved changes</dd> 
<dt>check</dt> 
<dd>Without parameter, show warnings starting from current node. With an element name as parameter, do the same on the element.</dd> 
<dt>fix</dt> 
<dd>Try to fix warning starting from current node. With an element name as parameter, do the same on the element. With &quot;&quot;!&quot;&quot; as parameter, try to fix warnings starting from root node by calling apply_fixes there.</dd> 
<dt>exit</dt> 
<dd>Exit shell</dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>parameters</h3>
<dl> 
<dt>root</dt> 
<dd>Root node of the configuration tree</dd> 
<dt>title</dt> 
<dd>UI title</dd> 
<dt>prompt</dt> 
<dd>UI prompt. The prompt will be completed with the location of the current node.</dd>
</dl> <h2>Methods</h2> <h3>run_loop</h3>
<p>Engage in user interaction until user enters '^D' (CTRL-D).</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Instance, Config::Model::Node,</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

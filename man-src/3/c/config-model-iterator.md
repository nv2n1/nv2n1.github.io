---
title: "Config::Model::Iterator(3)"
name: "config-model-iterator"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-iterator/"
description: "Config::Model::Iterator – Iterates forward or backward a configuration tree"
---

<p>Config::Model::Iterator – Iterates forward or backward a configuration tree</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model;
 # define configuration tree object
 my $model = Config::Model-&gt;new;
 $model-&gt;create_config_class(
    name    =&gt; "Foo",
    element =&gt; [
        [qw/bar baz/] =&gt; {
            type       =&gt; 'leaf',
            value_type =&gt; 'string',
            level =&gt; 'important' ,
        },
    ]
 );
 $model-&gt;create_config_class(
    name    =&gt; "MyClass",
    element =&gt; [
        foo_nodes =&gt; {
            type       =&gt; 'hash',     # hash id
            index_type =&gt; 'string',
            level =&gt; 'important' ,
            cargo      =&gt; {
                type              =&gt; 'node',
                config_class_name =&gt; 'Foo'
            },
        },
    ],
 );
 my $inst = $model-&gt;instance( root_class_name =&gt; 'MyClass' );
 # create some Foo objects
 $inst-&gt;config_root-&gt;load("foo_nodes:foo1 - foo_nodes:foo2  ") ;
 my $my_leaf_cb = sub {
    my ($iter, $data_r,$node,$element,$index, $leaf_object) = @_ ;
    print "leaf_cb called for ",$leaf_object-&gt;location,"\n" ;
 } ;
 my $my_hash_cb = sub {
    my ($iter, $data_r,$node,$element,@keys) = @_ ;
    print "hash_element_cb called for element $element with keys @keys\n" ;
 } ;
 my $iterator = $inst -&gt; iterator (
    leaf_cb         =&gt; $my_leaf_cb,
    hash_element_cb =&gt; $my_hash_cb ,
 );
 $iterator-&gt;start ;
 ### prints
 # hash_element_cb called for element foo_nodes with keys foo1 foo2
 # leaf_cb called for foo_nodes:foo1 bar
 # leaf_cb called for foo_nodes:foo1 baz
 # leaf_cb called for foo_nodes:foo2 bar
 # leaf_cb called for foo_nodes:foo2 baz</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a class that is able to iterate forward or backward a configuration tree. The iterator stops and calls back user defined subroutines on one of the following condition:</p>
<ul> <li>A configuration item contains an error (mostly undefined mandatory values)</li> <li>A configuration item contains warnings and the constructor's argument &quot;call_back_on_warning&quot; was set.</li> <li>A configuration item has a &quot;important&quot; level and the constructor's argument &quot;call_back_on_important&quot; was set.. See level parameter for details.</li>
</ul>
<p>The iterator supports going forward and backward (to support &quot;back&quot; and &quot;next&quot; buttons on a wizard widget).</p> <h2>CONSTRUCTOR</h2>
<p>The constructor should be used only by Config::Model::Instance with the iterator method.</p> <h2>Creating an iterator</h2>
<p>A iterator requires at least two kind of call-back: a call-back for leaf elements and a call-back for hash elements (which is also used for list elements).</p>
<p>These call-back must be passed when creating the iterator (the parameters are named &quot;leaf_cb&quot; and &quot;hash_element_cb&quot;)</p>
<p>Here are the the parameters accepted by &quot;iterator&quot;:</p> <h3>call_back_on_important</h3>
<p>Whether to call back when an important element is found (default 0).</p> <h3>call_back_on_warning</h3>
<p>Whether to call back when an item with warnings is found (default 0).</p> <h3>status</h3>
<p>Specifies the status of the element scanned by the wizard (default 'standard').</p> <h3>leaf_cb</h3>
<p>Subroutine called backed for leaf elements. See &quot;Callback prototypes&quot; in Config::Model::ObjTreeScanner for signature and details. (mandatory)</p> <h3>hash_element_cb</h3>
<p>Subroutine called backed for hash elements. See &quot;Callback prototypes&quot; in Config::Model::ObjTreeScanner for signature and details. (mandatory)</p> <h2>Custom callbacks</h2>
<p>By default, &quot;leaf_cb&quot; is called for all types of leaf elements (i.e enum. integer, strings, ...). But you can provide dedicated call-back for each type of leaf:</p>

<pre> enum_value_cb, integer_value_cb, number_value_cb, boolean_value_cb,
 uniline_value_cb, string_value_cb
</pre>
<p>Likewise, you can also provide a call-back dedicated to list elements with &quot;list_element_cb&quot;</p> <h2>Methods</h2> <h3>start</h3>
<p>Start the scan and perform call-back when needed. This function returns when the scan is completely done.</p> <h3>bail_out</h3>
<p>When called, a variable is set so that all call_backs returns as soon as possible. Used to abort wizard.</p> <h3>go_forward</h3>
<p>Set wizard in forward (default) mode.</p> <h3>go_backward</h3>
<p>Set wizard in backward mode.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Instance, Config::Model::Node, Config::Model::HashId, Config::Model::ListId, Config::Model::Value, Config::Model::CheckList, Config::Model::ObjTreeScanner,</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

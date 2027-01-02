---
title: "Config::Model::Report(3)"
name: "config-model-report"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-report/"
description: "Config::Model::Report – Reports data from config tree"
---

<p>Config::Model::Report – Reports data from config tree</p> <h2>VERSION</h2>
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
    ],
    description =&gt; [
        foo =&gt; 'some foo explanation',
        bar =&gt; 'some bar explanation',
    ]
 );
 $model-&gt;create_config_class(
    name =&gt; "MyClass",
    element =&gt; [
        foo =&gt; {
            type       =&gt; 'leaf',
            value_type =&gt; 'string'
        },
        bar =&gt; '*foo',
        my_enum =&gt; {
            type       =&gt; 'leaf',
            value_type =&gt; 'enum',
            choice     =&gt; [qw/A B C/],
            help       =&gt; {
                A =&gt; 'first letter',
                B =&gt; 'second letter',
                C =&gt; 'third letter',
            },
            description =&gt; 'some letters',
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
 my $inst = $model-&gt;instance(root_class_name =&gt; 'MyClass' );
 my $root = $inst-&gt;config_root ;
 # put data
 my $steps = 'foo=FOO my_enum=B hash_of_nodes:fr foo=bonjour -
   hash_of_nodes:en foo=hello ';
 $root-&gt;load( steps =&gt; $steps );
 print $root-&gt;report ;
 #  foo = FOO
 #
 #  my_enum = B
 #         DESCRIPTION: some letters
 #         SELECTED: second letter
 #
 # hash_of_nodes:en foo = hello
 #         DESCRIPTION: some foo explanation
 #
 # hash_of_nodes:fr foo = bonjour
 #         DESCRIPTION: some foo explanation</code></pre><h2>DESCRIPTION</h2>
<p>This module is used directly by Config::Model::Node to provide a human readable report of the configuration. This report includes the configuration values and (if provided by the model) the description of the configuration item and their effect.</p>
<p>A &quot;report&quot; shows &quot;all&quot; configuration items. An &quot;audit&quot; shows only configuration items which are different from their default value.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>No parameter. The constructor should be used only by Config::Model::Node.</p> <h2>Methods</h2> <h3>report</h3>
<p>Returns a string containing the configuration values and (if provided by the model) the description of the configuration item and their effect.</p>
<p>Parameters are:</p>
<dl> 
<dt>audit</dt> 
<dd>Set to 1 to report only configuration data different from default values. Default is 0.</dd> 
<dt>node</dt> 
<dd>Reference to the Config::Model::Node object that is dumped. All nodes and leaves attached to this node are also dumped.</dd>
</dl> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model,Config::Model::Node,Config::Model::Walker</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

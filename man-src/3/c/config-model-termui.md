---
title: "Config::Model::TermUI(3)"
name: "config-model-termui"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-termui/"
description: "Config::Model::TermUI – Interactive command line interface for cme"
---

<p>Config::Model::TermUI – Interactive command line interface for cme</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model;
 use Config::Model::TermUI ;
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
 my $ui = Config::Model::TermUI-&gt;new(
     root =&gt; $root ,
     title =&gt; 'My class ui',
     prompt =&gt; 'class ui',
 );
 # engage in user interaction
 $ui -&gt; run_loop ;
 print $root-&gt;dump_tree ;</code></pre><p>Once the synopsis above has been saved in "my_test.pl", you can achieve the same interactions as with "Config::Model::SimpleUI". Except that you can use TAB completion:</p><pre><code> class ui:$ ls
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
 class ui: hash_of_nodes:en $ ll
 name         value        type         comment
 foo          hello        string
 bar          bonjour      string
 class ui: hash_of_nodes:en $ ^D</code></pre><p>At the end, the test script dumps the configuration tree. The modified "bar" value can be found in there:</p><pre><code> foo=FOO
 hash_of_nodes:en
   foo=hello
   bar=bonjour -
 hash_of_nodes:fr
   foo=bonjour - -</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a helper to construct pure ASCII user interface on top of Term::ReadLine. To get better interaction you must install either Term::ReadLine::Gnu or Term::ReadLine::Perl.</p>
<p>Depending on your installation, either Term::ReadLine::Gnu or Term::ReadLine::Perl is used. See Term::ReadLine to override default choice.</p> <h2>Dependencies</h2>
<p>This module is optional and depends on Term::ReadLine to work. To reduce the dependency list of Config::Model, &quot;Term::ReadLine&quot; is only recommended. cme gracefully degrades to Config::Model::SimpleUI when necessary.</p> <h2>USER COMMAND SYNTAX</h2>
<p>See &quot;USER COMMAND SYNTAX&quot; in Config::Model::SimpleUI.</p> <h2>CONSTRUCTOR</h2> <h3>parameters</h3>
<dl> 
<dt>root</dt> 
<dd>Root node of the configuration tree</dd> 
<dt>title</dt> 
<dd>UI title</dd> 
<dt>prompt</dt> 
<dd>UI prompt. The prompt will be completed with the location of the current node.</dd>
</dl> <h2>Methods</h2> <h3>run_loop</h3>
<p>Engage in user interaction until user enters '^D' (CTRL-D).</p> <h2>BUGS</h2>
<ul> <li>Auto-completion is not complete.</li> <li>Auto-completion provides wrong choice when you try to &quot;cd&quot; in a hash where the index contains a white space. I.e. the correct command is &quot;cd foo:&quot;a b&quot;&quot; instead of &quot;cd foo: &quot;a b&quot;&quot; as proposed by auto completion.</li>
</ul> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Instance, Config::Model::Node,</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

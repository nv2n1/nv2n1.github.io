---
title: "Config::Model::SearchElement(3)"
name: "config-model-searchelement"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-searchelement/"
description: "Config::Model::SearchElement – Search an element in a configuration model"
---

<p>Config::Model::SearchElement – Search an element in a configuration model</p> <h2>VERSION</h2>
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
 my $step = 'foo=FOO hash_of_nodes:fr foo=bonjour -
   hash_of_nodes:en foo=hello ';
 $root-&gt;load( step =&gt; $step );
 # create searcher for manual search
 my $searcher = $root-&gt;searcher();
 # looking for foo element in the tree
 $searcher -&gt; prepare (element =&gt; 'foo') ;
 my @next = $searcher-&gt;next_step() ;
 print "next possible steps: @next\n";
 # next possible steps: foo hash_of_nodes
 # Looking for foo below hash_of_nodes
 $searcher-&gt;choose('hash_of_nodes') ;
 @next = $searcher-&gt;next_step() ;
 print "next possible steps: @next\n";
 # next possible steps: en fr
 # Looking for foo below fr
 $searcher-&gt;choose('fr') ;
 @next = $searcher-&gt;next_step() ;
 print "next possible steps: @next\n";
 # next possible steps: foo
 # last step
 $searcher-&gt;choose('foo') ;
 my $target = $searcher-&gt;current_object;
 print "Found '",$target-&gt;location,"'\n";
 # Found 'hash_of_nodes:fr foo'
 # automatic search setup
 my $element_call_back = sub { return 'hash_of_nodes' ;} ;
 my $id_call_back      = sub { return 'en' ;} ;
 $searcher-&gt;reset ;
 $target = $searcher-&gt;auto_choose($element_call_back, $id_call_back) ;
  print "Automatic search found '",$target-&gt;location,"'\n";
 # Automatic search found 'hash_of_nodes:en foo'</code></pre><h2>DESCRIPTION</h2>
<p>This modules provides a way to search for a configuration element in a configuration tree by exploring the configuration model.</p>
<p>For instance, suppose that you have a xorg.conf model and you know that you need to tune the &quot;MergedXinerama&quot; parameter, but you don't remember where is this parameter in the configuration tree. This module guides you through the tree to the(s) node(s) that contain this parameter.</p>
<p>This class should be invaluable to construct interactive user interfaces.</p>
<p>This module provides 2 search modes:</p>
<ul> <li>A manual search where you are guided step by step to the element you're looking for. At each step, the module returns you the possible paths to choose from. The user has to choose the correct path from the available paths. Most of the time, only one possibility is returned, so the user choice should be straightforward. In other case (more that one choice), the user has to decide the next step.</li> <li>An automatic search where you provide call-back that resolves the ambiguities in case of multiple paths.</li>
</ul> <h2>CONSTRUCTOR</h2>
<p>The constructor should be used only by Config::Model::Node.</p> <h2>Methods</h2> <h3>get_searchable_elements</h3>
<p>Return the list of elements found in model that can be searched in the configuration tree.</p> <h3>prepare</h3>
<p>Parameters: &quot;(element =&gt; ...)&quot;</p>
<p>Prepare the searcher to look for the element passed in the argument. Returns the searcher object (i.e. $self).</p> <h3>reset</h3>
<p>Re-initialize the search engine to redo the search from start</p> <h3>searched</h3>
<p>Returns the searched element name.</p> <h2>Manual search</h2> <h3>next_step</h3>
<p>Returns an array (or a ref depending on context) containing the next possible step to find the element you're looking for. The array ref can contain 1 or more elements.</p>
<p>If the array ref is empty, you can get the target element with &quot;current_object&quot;.</p> <h3>next_choice</h3>
<p>Returns an array ref containing the next non-obvious choice to find the element you're looking for.</p>
<p>If the array ref is empty, you can get the target element with &quot;current_object&quot;.</p> <h3>choose</h3>
<p>Parameters: &quot;( &lt;chosen_element_name&gt; )&quot;</p>
<p>Tell the search engine your choice. The chosen element name must be one of the possibilities given by &quot;next_step&quot;.</p> <h3>current_object</h3>
<p>Returns the object where the search engine is. It can be a node, a list, a hash, or a leaf element.</p> <h2>Automatic search</h2> <h3>auto_choose</h3>
<p>Parameters: &quot;( element_callback, id_call_back)&quot;</p>
<p>Finds the searched element with minimal user interaction.</p>
<p>&quot;element_callback&quot; is called when the search engine finds a node where more than one element can lead to the searched item.</p>
<p>&quot;id_call_back&quot; is called when the search engine finds a hash element or a list element which contain <b>no</b> or <b>more than 1</b> elements. In this case the call-back returns an id that is used by the search engine to get the target element.</p>
<p>Both call-back arguments are:</p>
<ul> <li>The current object (as returned by &quot;current_object&quot;)</li> <li>A list of possible choices</li>
</ul>
<p>For instance, your callback can be :</p>

<pre> my $id_cb = sub {
    my ($object,@choices) = @_ ;
    ....
    return $choice[1] ;
 }
</pre>
<p>Both call-back are expected to return a scalar value that is either:</p>
<ul> <li>An element name</li> <li>An id valid for the list or hash element returned by &quot;current_object&quot;.</li>
</ul> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Node, Config::Model::AnyId, Config::Model::ListId, Config::Model::HashId, Config::Model::Value,</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

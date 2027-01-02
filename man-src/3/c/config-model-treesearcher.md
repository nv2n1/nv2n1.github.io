---
title: "Config::Model::TreeSearcher(3)"
name: "config-model-treesearcher"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-treesearcher/"
description: "Config::Model::TreeSearcher – Search tree for match in value, description..."
---

<p>Config::Model::TreeSearcher – Search tree for match in value, description...</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model ;
 # define configuration tree object
 my $model = Config::Model-&gt;new ;
 $model -&gt;create_config_class (
    name =&gt; "MyClass",
    element =&gt; [
        foo =&gt; {
            type       =&gt; 'leaf',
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
 my $steps = 'baz:fr=bonjour baz:hr="dobar dan" foo="journalled"';
 $root-&gt;load( steps =&gt; $steps ) ;
 my @result = $root-&gt;tree_searcher(type =&gt; 'value')-&gt;search('jour');
 print join("\n",@result),"\n" ;
 # print
 #  baz:fr
 #  foo</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a way to search the content of a configuration tree. Given a keyword or a pattern, the search method scans the tree to find a value, a description or anything that match the given pattern (or keyword).</p> <h2>Constructor</h2> <h3>new (type =&gt; [ value | description ... ] )</h3>
<p>Creates a new searcher object. The &quot;type&quot; parameter can be:</p>
<dl> 
<dt>element</dt> 
 
<dt>value</dt> 
 
<dt>key</dt> 
 
<dt>summary</dt> 
 
<dt>description</dt> 
 
<dt>help</dt> 
 
<dt>all</dt> 
<dd>Search in all the items above</dd>
</dl> <h2>Methods</h2> <h3>search</h3>
<p>Parameters: &quot;(keyword)&quot;</p>
<p>Search the keyword or pattern in the tree. The search is done in a case insensitive manner. Returns a list of path pointing to the matching tree elements. See &quot;grab&quot; in Config::Model::Role::Grab for details on the path syntax.</p> <h2>BUGS</h2>
<p>Creating a class with just one search method may be overkill. OTOH, it may be extended later to provide iterative search.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::SearchElement, Config::Model::AnyThing</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

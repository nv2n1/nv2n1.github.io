---
title: "Config::Model::Backend::Json(3)"
name: "config-model-backend-json"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-json/"
description: "Config::Model::Backend::Json – Read and write config as a JSON data structure"
---

<p>Config::Model::Backend::Json – Read and write config as a JSON data structure</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model ;
 use Data::Dumper ;
 # define configuration tree object
 my $model = Config::Model-&gt;new ;
 $model -&gt;create_config_class (
    name =&gt; "MyClass",
    element =&gt; [
        [qw/foo bar/] =&gt; {
            type =&gt; 'leaf',
            value_type =&gt; 'string'
        },
        baz =&gt; {
            type =&gt; 'hash',
            index_type =&gt; 'string' ,
            cargo =&gt; {
                type =&gt; 'leaf',
                value_type =&gt; 'string',
            },
        },
    ],
  rw_config  =&gt; {
    backend =&gt; 'Json' ,
    config_dir =&gt; '/tmp',
    file  =&gt; 'foo.json',
    auto_create =&gt; 1,
  }
 ) ;
 my $inst = $model-&gt;instance(root_class_name =&gt; 'MyClass' );
 my $root = $inst-&gt;config_root ;
 my $steps = 'foo=yada bar="bla bla" baz:en=hello
             baz:fr=bonjour baz:hr="dobar dan"';
 $root-&gt;load( steps =&gt; $steps ) ;
 $inst-&gt;write_back ;</code></pre><p>Now, "/tmp/foo.yml" contains:</p><pre><code> {
   "bar" : "bla bla",
   "foo" : "yada",
   "baz" : {
      "hr" : "dobar dan",
      "en" : "hello",
      "fr" : "bonjour"
   }
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module is used directly by Config::Model to read or write the content of a configuration tree written with Json syntax in &quot;Config::Model&quot; configuration tree.</p>
<p>Note that undefined values are skipped for list element. I.e. if a list element contains &quot;('a',undef,'b')&quot;, the data structure only contains 'a','b'.</p>
<p>Note that you must install JSON module to use this backend.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Parameters: &quot;( node =&gt; $node_obj, name =&gt; 'Json' )&quot;</p>
<p>Inherited from Config::Model::Backend::Any. The constructor is called by Config::Model::BackendMgr.</p> <h3>read</h3>
<p>Of all parameters passed to this read call-back, only &quot;file_path&quot; is used. This parameter must be a Path::Tiny.</p>
<p>When a file is read, &quot;read&quot; returns 1.</p> <h3>write</h3>
<p>Of all parameters passed to this write call-back, only &quot;file_path&quot; is used. This parameter must be Path::Tiny object.</p>
<p>&quot;write&quot; returns 1.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::BackendMgr, Config::Model::Backend::Any,</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

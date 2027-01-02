---
title: "Config::Model::Backend::ShellVar(3)"
name: "config-model-backend-shellvar"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-shellvar/"
description: "Config::Model::Backend::ShellVar – Read and write config as a \"SHELLVAR\" data structure"
---

<p>Config::Model::Backend::ShellVar – Read and write config as a &quot;SHELLVAR&quot; data structure</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model;
 my $model = Config::Model-&gt;new;
 $model-&gt;create_config_class (
    name    =&gt; "MyClass",
    element =&gt; [
        [qw/foo bar/] =&gt; {qw/type leaf value_type string/}
    ],
   rw_config  =&gt; {
     backend =&gt; 'ShellVar',
     config_dir =&gt; '/tmp',
     file  =&gt; 'foo.conf',
     auto_create =&gt; 1,
   }
 );
 my $inst = $model-&gt;instance(root_class_name =&gt; 'MyClass' );
 my $root = $inst-&gt;config_root ;
 $root-&gt;load('foo=FOO1 bar=BAR1' );
 $inst-&gt;write_back ;</code></pre><p>File "foo.conf" now contains:</p><pre><code> ## This file was written by Config::Model
 ## You may modify the content of this file. Configuration
 ## modifications will be preserved. Modifications in
 ## comments may be mangled.
 ##
 foo="FOO1"
 bar="BAR1"</code></pre><h2>DESCRIPTION</h2>
<p>This module is used directly by Config::Model to read or write the content of a configuration tree written with &quot;SHELLVAR&quot; syntax in &quot;Config::Model&quot; configuration tree.</p>
<p>Note that undefined values are skipped for list element. I.e. if a list element contains &quot;('a',undef,'b')&quot;, the data structure contains 'a','b'.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Parameters: &quot;( node =&gt; $node_obj, name =&gt; 'shellvar' )&quot;</p>
<p>Inherited from Config::Model::Backend::Any. The constructor is called by Config::Model::BackendMgr.</p> <h3>read</h3>
<p>Of all parameters passed to this read call-back, only &quot;file_path&quot; is used.</p>
<p>When a file is read, &quot;read&quot; returns 1.</p> <h3>write</h3>
<p>Of all parameters passed to this write call-back, only &quot;file_path&quot; is used.</p>
<p>&quot;write&quot; returns 1.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::BackendMgr, Config::Model::Backend::Any,</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

---
title: "Config::Model::Backend::PlainFile(3)"
name: "config-model-backend-plainfile"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-plainfile/"
description: "Config::Model::Backend::PlainFile – Read and write config as plain file"
---

<p>Config::Model::Backend::PlainFile – Read and write config as plain file</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model;
 my $model = Config::Model-&gt;new;
 my $inst = $model-&gt;create_config_class(
    name =&gt; "WithPlainFile",
    element =&gt; [
        [qw/source new/] =&gt; { qw/type leaf value_type uniline/ },
    ],
    rw_config  =&gt; {
      backend =&gt; 'plain_file',
      config_dir =&gt; '/tmp',
    },
 );
 my $inst = $model-&gt;instance(root_class_name =&gt; 'WithPlainFile' );
 my $root = $inst-&gt;config_root ;
 $root-&gt;load('source=foo new=yes' );
 $inst-&gt;write_back ;</code></pre><p>Now "/tmp" directory contains 2 files: "source" and "new" with "foo" and "yes" inside.</p><h2>DESCRIPTION</h2>
<p>This module is used directly by Config::Model to read or write the content of a configuration tree written in several files. Each element of the node is written in a plain file.</p> <h2>Element type and file mapping</h2>
<p>Element values are written in one or several files depending on their type.</p>
<dl> 
<dt>leaf</dt> 
<dd>The leaf value is written in one file. This file can have several lines if the leaf type is &quot;string&quot;</dd> 
<dt>list</dt> 
<dd>The list content is written in one file. Each line of the file is a value of the list.</dd> 
<dt>hash</dt> 
<dd>Not supported</dd>
</dl> <h2>File mapping</h2>
<p>By default, the configuration file is named after the element name (like in synopsis above).</p>
<p>The &quot;file&quot; parameter can also be used to specify a file name that take into account the path in the tree using &amp;index() and &amp;element() functions from Config::Model::Role::ComputeFunction.</p>
<p>For instance, with the following model:</p>

<pre>    class_name =&gt; &quot;Foo&quot;,
    element =&gt; [
        string_a =&gt; { type =&gt; 'leaf', value_type =&gt; 'string'}
        string_b =&gt; { type =&gt; 'leaf', value_type =&gt; 'string'}
    ],
    rw_config =&gt; {
        backend =&gt; 'PlainFile',
        config_dir =&gt; 'foo',
        file =&gt; '&amp;element(-).&amp;element',
        file_mode =&gt; 0644,  # optional
    }
</pre>
<p>If the configuration is loaded with &quot;example string_a=something string_b=else&quot;, this backend writes &quot;&quot;something&quot;&quot; in file &quot;example.string_a&quot; and &quot;else&quot; in file &quot;example.string_b&quot;.</p>
<p>&quot;file_mode&quot; parameter can be used to set the mode of the written file. &quot;file_mode&quot; value can be in any form supported by &quot;chmod&quot; in Path::Tiny.</p> <h2>Methods</h2> <h3>read_leaf</h3>
<p>Parameters: &quot;(obj, elt, check, file, args)&quot;</p>
<p>Called by read method to read the file of a leaf element. &quot;args&quot; contains the arguments passed to read method.</p> <h3>read_hash (obj,elt,check,file,args);</h3>
<p>Like read_leaf for hash elements.</p> <h3>read_list</h3>
<p>Parameters: &quot;(obj, elt, check, file, args)&quot;</p>
<p>Like read_leaf for list elements.</p> <h3>write</h3>
<p>&quot;write&quot; writes a file for each element of the calling class. Works only for leaf and list elements. Other element type are skipped. Always return 1 (unless it died before).</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::BackendMgr, Config::Model::Backend::Any,</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

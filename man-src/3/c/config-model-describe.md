---
title: "Config::Model::Describe(3)"
name: "config-model-describe"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-describe/"
description: "Config::Model::Describe – Provide a description of a node element"
---

<p>Config::Model::Describe – Provide a description of a node element</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model;
 # define configuration tree object
 my $model = Config::Model-&gt;new;
  $model-&gt;create_config_class(
    name    =&gt; "Foo",
    element =&gt; [
        [qw/foo bar/] =&gt; {
            type       =&gt; 'leaf',
            value_type =&gt; 'string'
        },
    ]
 );
 $model -&gt;create_config_class (
    name =&gt; "MyClass",
    element =&gt; [
        [qw/foo bar/] =&gt; {
            type       =&gt; 'leaf',
            value_type =&gt; 'string'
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
 ) ;
 my $inst = $model-&gt;instance(root_class_name =&gt; 'MyClass' );
 my $root = $inst-&gt;config_root ;
 # put data
 my $steps = 'foo=FOO hash_of_nodes:fr foo=bonjour -
   hash_of_nodes:en foo=hello ';
 $root-&gt;load( steps =&gt; $steps );
 print $root-&gt;describe ;
 ### prints
 # name          type       value          comment
 # foo           string     FOO
 # bar           string     [undef]
 # hash_of_nodes node hash  &lt;Foo&gt;          keys: "en" "fr"</code></pre><h2>DESCRIPTION</h2>
<p>This module is used directly by Config::Model::Node to describe a node element. This module returns a human readable string that shows the content of a configuration node.</p>
<p>For instance (as shown by &quot;fstab&quot; example:</p>

<pre> name         type         value        comment
 fs_spec      string       [undef]      mandatory
 fs_vfstype   enum         [undef]      choice: auto davfs ext2 ext3 swap proc iso9660 vfat ignore, mandatory
 fs_file      string       [undef]      mandatory
 fs_freq      boolean      0
 fs_passno    integer      0
</pre>
<p>This module is also used by the &quot;ll&quot; command of Config::Model::TermUI.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>No parameter. The constructor should be used only by Config::Model::Node.</p> <h2>Methods</h2> <h3>describe</h3>
<p>Return a description string.</p>
<p>Parameters are:</p>
<dl> 
<dt>node</dt> 
<dd>Reference to a Config::Model::Node object. Mandatory</dd> 
<dt>element</dt> 
<dd>Describe only this element from the node. Optional. All elements are described if omitted.</dd> 
<dt>pattern</dt> 
<dd>Describe the element matching the regexp ref. Example:  <pre> describe =&gt; ( pattern =&gt; qr/^foo/ )
    </pre> </dd> 
<dt>hide_empty</dt> 
<dd>Boolean. Whether to hide empty value (i.e. &quot;undef&quot; or '') or not. Default is false.</dd> 
<dt>verbose</dt> 
<dd>Boolean. Display more information with each element. Default is false.</dd>
</dl> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model,Config::Model::Node,Config::Model::ObjTreeScanner</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

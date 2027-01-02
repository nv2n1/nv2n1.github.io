---
title: "Config::Model::DumpAsData(3)"
name: "config-model-dumpasdata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-dumpasdata/"
description: "Config::Model::DumpAsData – Dump configuration content as a perl data structure"
---

<p>Config::Model::DumpAsData – Dump configuration content as a perl data structure</p> <h2>VERSION</h2>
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
 ) ;
 my $inst = $model-&gt;instance(root_class_name =&gt; 'MyClass' );
 my $root = $inst-&gt;config_root ;
 # put some data in config tree the hard way
 $root-&gt;fetch_element('foo')-&gt;store('yada') ;
 $root-&gt;fetch_element('bar')-&gt;store('bla bla') ;
 $root-&gt;fetch_element('baz')-&gt;fetch_with_id('en')-&gt;store('hello') ;
 # put more data the easy way
 my $steps = 'baz:fr=bonjour baz:hr="dobar dan"';
 $root-&gt;load( steps =&gt; $steps ) ;
 print Dumper($root-&gt;dump_as_data);
 # $VAR1 = {
 #         'bar' =&gt; 'bla bla',
 #         'baz' =&gt; {
 #                    'en' =&gt; 'hello',
 #                    'fr' =&gt; 'bonjour',
 #                    'hr' =&gt; 'dobar dan'
 #                  },
 #         'foo' =&gt; 'yada'
 #       };</code></pre><h2>DESCRIPTION</h2>
<p>This module is used directly by Config::Model::Node to dump the content of a configuration tree in perl data structure.</p>
<p>The perl data structure is a hash of hash. Only CheckList content is stored in an array ref.</p>
<p>User can pass a sub reference to apply to values of boolean type. This sub can be used to convert the value to an object representing a boolean like boolean. (since 2.129)</p>
<p>Note that undefined values are skipped for list element. I.e. if a list element contains &quot;('a',undef,'b')&quot;, the data structure then contains 'a','b'.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>No parameter. The constructor should be used only by Config::Model::Node.</p> <h2>Methods</h2> <h3>dump_as_data</h3>
<p>Return a perl data structure</p>
<p>Parameters are:</p>
<dl> 
<dt>node</dt> 
<dd>Reference to a Config::Model::Node object. Mandatory</dd> 
<dt>full_dump</dt> 
<dd>Also dump default values in the data structure. Useful if the dumped configuration data is used by the application. This parameter is deprecated in favor of mode parameter.</dd> 
<dt>mode</dt> 
<dd>Note that &quot;mode&quot; parameter is also accepted and overrides &quot;full_dump&quot; parameter. See &quot;fetch&quot; in Config::Model::Value for details on &quot;mode&quot;.</dd> 
<dt>skip_auto_write</dt> 
<dd>Skip node that have a &quot;perl write&quot; capability in their model. See Config::Model::BackendMgr. <p>This option must be used when using DumpAsData: to write back configuration data. When a configuration model contains several backends (one at the tree root and others in tree nodes), setting this option ensure that the &quot;root&quot; configuration file does not contain data duplicated in configuration file of others tree nodes.</p> </dd> 
<dt>auto_vivify</dt> 
<dd>Scan and create data for nodes elements even if no actual data was stored in them. This may be useful to trap missing mandatory values.</dd> 
<dt>ordered_hash_as_list</dt> 
<dd>By default, ordered hash (i.e. the order of the keys are important) are dumped as Perl list. This is the faster way to dump such hashed while keeping the key order. But it's the less readable way. <p>When this parameter is 1 (default), the ordered hash is dumped as a list:</p>  <pre>  my_hash =&gt; [ A =&gt; 'foo', B =&gt; 'bar', C =&gt; 'baz' ]
    </pre> <p>When this parameter is set as 0, the ordered hash is dumped with a special key that specifies the order of keys. E.g.:</p>  <pre>  my_hash =&gt; {
   __my_hash_order =&gt; [ 'A', 'B', 'C' ] ,
   B =&gt; 'bar', A =&gt; 'foo', C =&gt; 'baz'
  }
    </pre> </dd> 
<dt>to_boolean</dt> 
<dd>Sub reference to map a value of type boolean to a boolean class (since 2.129). For instance:  <pre> to_boolean =&gt; sub { boolean($_[0]); }
    </pre> <p>Default is &quot;sub { return $_[0] }&quot;</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model,Config::Model::Node,Config::Model::ObjTreeScanner</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

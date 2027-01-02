---
title: "Config::Model::Dumper(3)"
name: "config-model-dumper"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-dumper/"
description: "Config::Model::Dumper – Serialize data of config tree"
---

<p>Config::Model::Dumper – Serialize data of config tree</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model ;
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
 # dump only customized data
 print $root-&gt;dump_tree;</code></pre><h2>DESCRIPTION</h2>
<p>This module is used directly by Config::Model::Node to serialize configuration data in a compact (but readable) string.</p>
<p>The serialization can be done in standard mode where only customized values are dumped in the string. I.e. only data modified by the user are dumped.</p>
<p>All other mode supported by &quot;fetch&quot; in Config::Model::Value can be used, for instance, to get default values.</p>
<p>The serialized string can be used by Config::Model::Loader to store the data back into a configuration tree.</p>
<p>Note that undefined values are skipped for list element. I.e. if a list element contains &quot;('a',undef,'b')&quot;, the dump then contains 'a','b'.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>No parameter. The constructor should be used only by Config::Model::Node.</p> <h2>Methods</h2> <h3>dump_tree</h3>
<p>Return a string that contains a dump of the object tree with all the values. This string follows the convention defined by Config::Model::Loader.</p>
<p>The serialized string can be used by Config::Model::Loader to store the data back into a configuration tree.</p>
<p>Parameters are:</p>
<dl> 
<dt>mode</dt> 
<dd>&quot;full&quot; dumps all configuration data including default values. <p>All mode values from &quot;fetch&quot; in Config::Model::Value can be used.</p> <p>By default, the dump contains only data modified by the user (i.e. &quot;custom&quot; data that differ from default or preset values).</p> </dd> 
<dt>node</dt> 
<dd>Reference to the Config::Model::Node object that is dumped. All nodes and leaves attached to this node are also dumped.</dd> 
<dt>skip_auto_write ( &lt;backend_name&gt; )</dt> 
<dd>Skip node that have a write capability matching &quot;backend_name&quot; in their model. See Config::Model::BackendMgr. <p>This option must be used when using Dumper to write back configuration data. When a configuration model contains several backends (one at the tree root and others in tree nodes), setting this option ensure that the &quot;root&quot; configuration file does not contain data duplicated in configuration file of others tree nodes.</p> </dd> 
<dt>auto_vivify</dt> 
<dd>Scan and create data for nodes elements even if no actual data was stored in them. This may be useful to trap missing mandatory values. (default: 0)</dd> 
<dt>check</dt> 
<dd>Check value before dumping. Valid check are 'yes', 'no' and 'skip'.</dd>
</dl> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model,Config::Model::Node,Config::Model::Loader</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

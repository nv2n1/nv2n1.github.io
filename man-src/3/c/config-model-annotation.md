---
title: "Config::Model::Annotation(3)"
name: "config-model-annotation"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-annotation/"
description: "Config::Model::Annotation – Read and write configuration annotations"
---

<p>Config::Model::Annotation – Read and write configuration annotations</p> <h2>VERSION</h2>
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
 $root-&gt;fetch_element('baz')-&gt;fetch_with_id('en')-&gt;store('hello') ;
 # put annotation the hard way
 $root-&gt;fetch_element('foo')-&gt;annotation('english') ;
 $root-&gt;fetch_element('baz')-&gt;fetch_with_id('en')-&gt;annotation('also english') ;
 # put more data the easy way
 my $steps = 'baz:fr=bonjour#french baz:hr="dobar dan"#croatian';
 $root-&gt;load( steps =&gt; $steps ) ;
 # dump resulting tree with annotations
 print $root-&gt;dump_tree;
 # save annotations
 my $annotate_saver = Config::Model::Annotation
  -&gt; new (
          config_class_name =&gt; 'MyClass',
          instance =&gt; $inst ,
          root_dir =&gt; '/tmp/', # for test
         ) ;
 $annotate_saver-&gt;save ;
 # now check content of /tmp/config-model/MyClass-note.pl</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an object that read and write annotations (a bit like comments) to and from a configuration tree and save them in a file (not configuration file). This module can be used to save annotation for configuration files that do not support comments.</p>
<p>THis module should not be used for configuration files that support comments.</p>
<p>Depending on the effective id of the process, the annotation is saved in:</p>
<ul> <li>&quot;/var/lib/config-model/&lt;model_name&gt;-note.yml&quot; for root (EUID == 0)</li> <li>&quot;~/.config-model/&lt;model_name&gt;-note.yml&quot; for normal user (EUID &gt; 0)</li>
</ul> <h2>CONSTRUCTOR</h2>
<p>Quite standard. The constructor is passed a Config::Model::Instance object.</p> <h2>METHODS</h2> <h3>save</h3>
<p>Save annotations in a file (See DESCRIPTION)</p> <h3>load</h3>
<p>Loads annotations from a file (See DESCRIPTION)</p> <h2>CAVEATS</h2>
<p>This module is currently not used.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Node, Config::Model::Loader, Config::Model::Searcher, Config::Model::Value,</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

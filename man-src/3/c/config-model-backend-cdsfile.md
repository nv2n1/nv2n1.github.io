---
title: "Config::Model::Backend::CdsFile(3)"
name: "config-model-backend-cdsfile"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-cdsfile/"
description: "Config::Model::Backend::CdsFile – Read and write config as a Cds data structure"
---

<p>Config::Model::Backend::CdsFile – Read and write config as a Cds data structure</p> <h2>VERSION</h2>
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
     backend =&gt; 'cds_file' ,
     config_dir =&gt; '/tmp',
     file  =&gt; 'foo.pl',
     auto_create =&gt; 1,
  }
 ) ;
 my $inst = $model-&gt;instance(root_class_name =&gt; 'MyClass' );
 my $root = $inst-&gt;config_root ;
 my $steps = 'foo=yada bar="bla bla" baz:en=hello
             baz:fr=bonjour baz:hr="dobar dan"';
 $root-&gt;load( steps =&gt; $steps ) ;
 $inst-&gt;write_back ;</code></pre><p>Now, "/tmp/foo.pl" contains:</p><pre><code> {
   bar =&gt; 'bla bla',
   baz =&gt; {
     en =&gt; 'hello',
     fr =&gt; 'bonjour',
     hr =&gt; 'dobar dan'
   },
   foo =&gt; 'yada'
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module is used directly by Config::Model to read or write the content of a configuration tree written with Cds syntax in &quot;Config::Model&quot; configuration tree.</p>
<p>Note:</p>
<ul> <li>Undefined values are skipped for list element. I.e. if a list element contains &quot;('a',undef,'b')&quot;, the data structure contains 'a','b'.</li> <li>Cds file is not created (and may be deleted) when no data is to be written.</li>
</ul> <h2>backend parameter</h2> <h3>config_dir</h3>
<p>Mandoatory parameter to specify where is the Cds configuration file.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Inherited from Config::Model::Backend::Any. The constructor is called by Config::Model::BackendMgr.</p> <h3>read</h3>
<p>Of all parameters passed to this read call-back, only &quot;file_path&quot; is used.</p>
<p>It can also be undef. In which case &quot;read&quot; returns 0.</p>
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

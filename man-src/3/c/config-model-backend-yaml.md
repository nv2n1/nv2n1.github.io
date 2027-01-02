---
title: "Config::Model::Backend::Yaml(3)"
name: "config-model-backend-yaml"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-yaml/"
description: "Config::Model::Backend::Yaml – Read and write config as a YAML data structure"
---

<p>Config::Model::Backend::Yaml – Read and write config as a YAML data structure</p> <h2>VERSION</h2>
<p>version 2.134</p> <h2>SYNOPSIS</h2>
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
    backend =&gt; 'yaml',
    config_dir =&gt; '/tmp',
    file  =&gt; 'foo.yml',
    auto_create =&gt; 1,
  }
 ) ;
 my $inst = $model-&gt;instance(root_class_name =&gt; 'MyClass' );
 my $root = $inst-&gt;config_root ;
 my $steps = 'foo=yada bar="bla bla" baz:en=hello
             baz:fr=bonjour baz:hr="dobar dan"';
 $root-&gt;load( steps =&gt; $steps ) ;
 $inst-&gt;write_back ;</code></pre><p>Now, "/tmp/foo.yml" contains:</p><pre><code> ---
 bar: bla bla
 baz:
   en: hello
   fr: bonjour
   hr: dobar dan
 foo: yada</code></pre><h2>DESCRIPTION</h2>
<p>This module is used directly by Config::Model to read or write the content of a configuration tree written with YAML syntax in &quot;Config::Model&quot; configuration tree.</p>
<p>Note:</p>
<ul> <li>Undefined values are skipped for list element. I.e. if a list element contains &quot;('a',undef,'b')&quot;, the data structure contains 'a','b'.</li> <li>YAML file is not created (and may be deleted) when no data is to be written.</li>
</ul> <h3>Class with only one hash element</h3>
<p>If the root node contains a single hash or list element, only the content of this hash is written in a YAML file.</p>
<p>For example, if a class contains:</p>

<pre>      element =&gt; [
        baz =&gt; {
            type =&gt; 'hash',
            index_type =&gt; 'string' ,
            cargo =&gt; {
                type =&gt; 'leaf',
                value_type =&gt; 'string',
            },
        },
</pre>
<p>If the configuration is loaded with:</p>

<pre> $root-&gt;load(&quot;baz:one=un baz:two=deux&quot;)
</pre>
<p>Then the written YAML file does <b>not</b> show &quot;baz&quot;:</p>

<pre> ---
 one: un
 two: deux
</pre>
<p>Likewise, a YAML file for a class with a single list &quot;baz&quot; element would be written with:</p>

<pre> ---
 - un
 - deux
</pre> <h2>YAML class</h2>
<p>As of v2.129, this backend uses YAML::XS 0.69 or later.</p>
<p>For security reason, loading a Perl blessed object is disabled.</p>
<p>Value of type boolean are written as boolean values in YAML files.</p> <h2>backend parameter</h2> <h3>yaml_class</h3>
<p>This parameter is ignored as of version 2.129.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Parameters: &quot;( node =&gt; $node_obj, name =&gt; 'yaml' )&quot;</p>
<p>Inherited from Config::Model::Backend::Any. The constructor is called by Config::Model::BackendMgr.</p> <h3>read</h3>
<p>Read YAML file and load into $node_obj tree.</p>
<p>When a file is read, &quot;read&quot; returns 1.</p> <h3>write</h3>
<p>Write YAML File using $node_obj data.</p>
<p>&quot;write&quot; returns 1.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::BackendMgr, Config::Model::Backend::Any, YAML::XS</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2018 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/Config-Model-Backend-Yaml&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/C/Config-Model-Backend-Yaml&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=Config-Model-Backend-Yaml&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=Config::Model::Backend::Yaml&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;ddumont at cpan.org&quot;, or through the web interface at &lt;https://github.com/dod38fr/config-model-backend-yaml/issues&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;http://github.com/dod38fr/config-model-backend-yaml&gt;</p>

<pre>  git clone git://github.com/dod38fr/config-model-backend-yaml.git
</pre>

---
title: "Config::Model::BackendMgr(3)"
name: "config-model-backendmgr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backendmgr/"
description: "Config::Model::BackendMgr – Load configuration node on demand"
---

<p>Config::Model::BackendMgr – Load configuration node on demand</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> # Use BackendMgr to write data in Yaml file
 # This example requires Config::Model::Backend::Yaml which is now
 # shipped outside of Config::Model. Please get it on CPAN
 use Config::Model;
 # define configuration tree object
 my $model = Config::Model-&gt;new;
 $model-&gt;create_config_class(
    name    =&gt; "Foo",
    element =&gt; [
      'foo' =&gt; {
        'value_type' =&gt; 'string',
        'type' =&gt; 'leaf'
      },
      'bar' =&gt; '*foo'
    ]
 );
 $model-&gt;create_config_class(
    name =&gt; "MyClass",
    # rw_config spec is used by Config::Model::BackendMgr
    rw_config =&gt; {
        backend     =&gt; 'yaml',
        config_dir  =&gt; '/tmp/',
        file        =&gt; 'my_class.yml',
        auto_create =&gt; 1,
    },
    element =&gt; [
      'foo' =&gt; {
        'value_type' =&gt; 'string',
        'type' =&gt; 'leaf'
      },
      'bar' =&gt; '*foo'
      hash_of_nodes =&gt; {
          type       =&gt; 'hash',     # hash id
          index_type =&gt; 'string',
          cargo      =&gt; {
              type              =&gt; 'node',
              config_class_name =&gt; 'Foo'
          },
      },
    ],
 );
 my $inst = $model-&gt;instance( root_class_name =&gt; 'MyClass' );
 my $root = $inst-&gt;config_root;
 # put data
 my $steps = 'foo=FOO hash_of_nodes:fr foo=bonjour -
   hash_of_nodes:en foo=hello ';
 $root-&gt;load( steps =&gt; $steps );
 $inst-&gt;write_back;
 # now look at file /tmp/my_class.yml</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a way to specify how to load or store configuration data within the model.</p>
<p>With these specifications, all configuration information is read during creation of a node (which triggers the creation of a backend manager object) and written back when write_back method is called either on the instance.</p>
<p>This load/store can be done with different backends:</p>
<ul> <li>Any of the &quot;Config::Model::Backend::*&quot; classes available on your system. For instance &quot;Config::Model::Backend::Yaml&quot;.</li> <li>&quot;cds_file&quot;: Config dump string (cds) in a file. I.e. a string that describes the content of a configuration tree is loaded from or saved in a text file. This format is defined by this project. See &quot;load string syntax&quot; in Config::Model::Loader.</li> <li>&quot;perl_file&quot;: Perl data structure (perl) in a file. See Config::Model::DumpAsData for details on the data structure. Now handled by Config::Model::Backend::PerlFile</li>
</ul>
<p>When needed, &quot;write_back&quot; method can be called on the instance (See Config::Model::Instance) to store back all configuration information.</p> <h2>Backend specification</h2>
<p>The backend specification is provided as an attribute of a Config::Model::Node specification. These attributes are optional: A node without &quot;rw_config&quot; attribute must rely on another node to read or save its data.</p>
<p>When needed (usually for the root node), the configuration class is declared with a &quot;rw_config&quot; parameter which specifies the read/write backend configuration.</p> <h3>Parameters available for all backends</h3>
<p>The following parameters are accepted by all backends:</p>
<dl> 
<dt>config_dir</dt> 
<dd>Specify configuration directory. This parameter is optional as the directory can be hardcoded in the backend class. &quot;config_dir&quot; beginning with '&quot;~&quot;' is munged so &quot;~&quot; is replaced by &quot;File::HomeDir-&gt;my_data&quot;. See File::HomeDir for details.</dd> 
<dt>file</dt> 
<dd>Specify configuration file name (without the path). This parameter is optional as the file name can be hardcoded in the backend class. <p>The configuration file name can be specified with &amp;index keyword when a backend is associated to a node contained in a hash. For instance, with &quot;file&quot; set to &quot;&amp;index.conf&quot;:</p>  <pre> service    # hash element
   foo      # hash index
     nodeA  # values of nodeA are stored in foo.conf
   bar      # hash index
     nodeB  # values of nodeB are  stored in bar.conf
    </pre> <p>Likewise, the keyword &amp;element can be used to specify the file name. For instance, with &quot;file&quot; set to &quot;&amp;element-&amp;index.conf&quot;:</p>  <pre> service    # hash element
   foo      # hash index
     nodeA  # values of nodeA are stored in service.foo.conf
   bar      # hash index
     nodeB  # values of nodeB are  stored in service.bar.conf
    </pre> </dd> 
<dt>file_mode</dt> 
<dd>&quot;file_mode&quot; parameter can be used to set the mode of the written file(s). &quot;file_mode&quot; value can be in any form supported by &quot;chmod&quot; in Path::Tiny. Example:  <pre>  file_mode =&gt; 0664,
  file_mode =&gt; '0664',
  file_mode =&gt; 'g+w'
    </pre> </dd> 
<dt>os_config_dir</dt> 
<dd>Specify alternate location of a configuration directory depending on the OS (as returned by $^O, see &quot;PLATFORMS&quot; in perlport). For instance:  <pre> config_dir =&gt; '/etc/ssh',
 os_config_dir =&gt; { darwin =&gt; '/etc' }
    </pre> </dd> 
<dt>default_layer</dt> 
<dd>Optional. Specifies where to find a global configuration file that specifies default values. For instance, this is used by OpenSSH to specify a global configuration file (&quot;/etc/ssh/ssh_config&quot;) that is overridden by user's file:  <pre> default_layer =&gt; {
    os_config_dir =&gt; { 'darwin' =&gt; '/etc' },
    config_dir    =&gt; '/etc/ssh',
    file          =&gt; 'ssh_config'
 }
    </pre> <p>Only the 3 above parameters can be specified in &quot;default_layer&quot;.</p> </dd> 
<dt>auto_create</dt> 
<dd>By default, an exception is thrown if no read was successful. This behavior can be overridden by specifying &quot;auto_create =&gt; 1&quot; in one of the backend specification. For instance:  <pre> rw_config  =&gt; {
     backend =&gt; 'IniFile',
     config_dir =&gt; '/tmp',
     file  =&gt; 'foo.conf',
     auto_create =&gt; 1
 },
    </pre> <p>Setting &quot;auto_create&quot; to 1 is necessary to create a configuration from scratch</p> </dd> 
<dt>auto_delete</dt> 
<dd>Delete configuration files that contains no data. (default is to leave an empty file)</dd>
</dl> <h3>Config::Model::Backend::* backends</h3>
<p>Specify the backend name and the parameters of the backend defined in their documentation.</p>
<p>For instance:</p>

<pre> rw_config =&gt; {
     backend     =&gt; 'yaml',
     config_dir  =&gt; '/tmp/',
     file        =&gt; 'my_class.yml',
 },
</pre>
<p>See Config::Model::Backend::Yaml for more details for this backend.</p> <h3>Your own backend</h3>
<p>You can also write a dedicated backend. See How to write your own backend for details.</p> <h2>Test setup</h2>
<p>By default, configurations files are read from the directory specified by &quot;config_dir&quot; parameter specified in the model. You may override the &quot;root&quot; directory for test.</p> <h2>Methods</h2> <h3>support_annotation</h3>
<p>Returns 1 if at least the backend supports read and write annotations (aka comments) in the configuration file.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Instance, Config::Model::Node, Config::Model::Dumper</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

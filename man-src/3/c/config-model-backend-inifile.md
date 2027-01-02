---
title: "Config::Model::Backend::IniFile(3)"
name: "config-model-backend-inifile"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-inifile/"
description: "Config::Model::Backend::IniFile – Read and write config as a INI file"
---

<p>Config::Model::Backend::IniFile – Read and write config as a INI file</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model;
 my $model = Config::Model-&gt;new;
 $model-&gt;create_config_class (
    name    =&gt; "IniClass",
    element =&gt; [
        [qw/foo bar/] =&gt; {
            type =&gt; 'list',
            cargo =&gt; {qw/type leaf value_type string/}
        }
    ]
 );
 # model for free INI class name and constrained class parameters
 $model-&gt;create_config_class(
    name =&gt; "MyClass",
    element =&gt; [
        ini_class =&gt; {
            type   =&gt; 'hash',
            index_type =&gt; 'string',
            cargo =&gt; {
                type =&gt; 'node',
                config_class_name =&gt; 'IniClass'
            },
        },
    ],
   rw_config  =&gt; {
     backend =&gt; 'IniFile',
     config_dir =&gt; '/tmp',
     file  =&gt; 'foo.conf',
     store_class_in_hash =&gt; 'ini_class',
     auto_create =&gt; 1,
   }
 );
 my $inst = $model-&gt;instance(root_class_name =&gt; 'MyClass' );
 my $root = $inst-&gt;config_root ;
 $root-&gt;load('ini_class:ONE foo=FOO1 bar=BAR1 -
              ini_class:TWO foo=FOO2' );
 $inst-&gt;write_back ;</code></pre><p>Now "/tmp/foo.conf" contains:</p><pre><code> ## file written by Config::Model
 [ONE]
 foo=FOO1
 bar=BAR1
 [TWO]
 foo=FOO2</code></pre><h2>DESCRIPTION</h2>
<p>This module is used directly by Config::Model to read or write the content of a configuration tree written with INI syntax in &quot;Config::Model&quot; configuration tree.</p>
<p>This INI file can have arbitrary comment delimiter. See the example in the SYNOPSIS that sets a semi-column as comment delimiter. By default the comment delimiter is '#' like in Shell or Perl.</p>
<p>Note that undefined values are skipped for list element. I.e. when a list element contains &quot;('a',undef,'b')&quot;, the data structure contains 'a','b'.</p> <h2>Limitations</h2> <h3>Structure</h3>
<p>Structure of the Config::Model must be very simple. Either:</p>
<ul> <li>A single class with hash of leaves elements.</li> <li>2 levels of classes. The top level has nodes elements. All other classes have only leaf elements.</li>
</ul> <h2>Comments in Ini file</h2>
<p>This backend tries to read and write comments from configuration file. The comments are stored as annotation within the configuration tree. Comments extraction is based on best estimation as to which parameter the comment may apply. Wrong estimations are possible.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Parameters: &quot;( node =&gt; $node_obj, name =&gt; 'inifile' )&quot;</p>
<p>Inherited from Config::Model::Backend::Any. The constructor is called by Config::Model::BackendMgr.</p> <h2>Parameters</h2>
<p>Optional parameters declared in the model:</p> <h3>comment_delimiter</h3>
<p>Change the character that starts comments in the INI file. Default is '&quot;#&quot;'.</p>
<p>Some Ini files allows comments to begin with several characters (e.g. &quot;#&quot; or &quot;;&quot;). In this case, set &quot;comment_delimiter&quot; to the possible characters (e.g &quot;&quot;#;&quot;&quot;). The first character is used to write back comments. (In the example above, comment &quot;; blah&quot; is written back as &quot;# blah&quot;.</p> <h3>store_class_in_hash</h3>
<p>See &quot;Arbitrary class name&quot;</p> <h3>section_map</h3>
<p>Is a kind of exception of the above rule. See also &quot;Arbitrary class name&quot;</p> <h3>force_lc_section</h3>
<p>Boolean. When set, sections names are converted to lowercase.</p> <h3>force_lc_key</h3>
<p>Idem for key name</p> <h3>force_lc_value</h3>
<p>Idem for all values.</p> <h3>split_list_value</h3>
<p>Some INI values are in fact a list of items separated by a space or a comma. This parameter specifies the regex to use to split the value into a list. This applies only to &quot;list&quot; elements.</p> <h3>join_list_value</h3>
<p>Conversely, the list element split with &quot;split_list_value&quot; needs to be written back with a string to join them. Specify this string (usually ' ' or ', ') with &quot;join_list_value&quot;.</p> <h3>split_check_list_value</h3>
<p>Some INI values are in fact a check list of items separated by a space or a comma. This parameter specifies the regex to use to split the value read from the file into a list of items to check. This applies only to &quot;check_list&quot; elements.</p> <h3>join_check_list_value</h3>
<p>Conversely, the check_list element split with &quot;split_list_value&quot; needs to be written back with a string to join them. Specify this string (usually ' ' or ', ') with &quot;join_check_list_value&quot;.</p> <h3>write_boolean_as</h3>
<p>Array ref. Reserved for boolean value. Specify how to write a boolean value. Default is &quot;[0,1]&quot; which may not be the most readable. &quot;write_boolean_as&quot; can be specified as &quot;['false','true']&quot; or &quot;['no','yes']&quot;.</p> <h3>assign_char</h3>
<p>Character used to assign value in INI file. Default is &quot;=&quot;.</p> <h3>assign_with</h3>
<p>String used write assignment in INI file. Default is &quot;&quot; = &quot;&quot;.</p> <h3>quote_value</h3>
<p>How to quote value in INI file. Currrently only &quot;shell_style&quot; is supported for &quot;quote_value&quot;.</p>
<p>E.g. INI backend declaration can contain this parameter:</p>

<pre>   quote_value =&gt; 'shell_style'
</pre>
<p>Here are some example of quoted values. The 3 columns shows the original value in file, how it's stored internally and how it's written back:</p>

<pre>   # read    =&gt; shown   =&gt; write
   &quot;foo&quot;     =&gt; foo     =&gt; &quot;foo&quot;
   &quot;foo bar&quot; =&gt; foo bar =&gt; &quot;foo bar&quot;
   &quot;20&quot;x&quot;4&quot;  =&gt; 20x4    =&gt; &quot;20x4&quot;
</pre> <h2>Mapping between INI structure and model</h2>
<p>INI file typically have the same structure with 2 different conventions. The class names can be imposed by the application or may be chosen by user.</p> <h3>Imposed class name</h3>
<p>In this case, the class names must match what is expected by the application. The elements of each class can be different. For instance:</p>

<pre>  foo = foo_v
  [ A ]
  bar = bar_v
  [ B ]
  baz = baz_v
</pre>
<p>In this case, class &quot;A&quot; and class &quot;B&quot; do not use the same configuration class.</p>
<p>The model has this structure:</p>

<pre> Root class
 |- leaf element foo
 |- node element A of class_A
 |  \- leaf element bar
 \- node element B of class_B
    \-  leaf element baz
</pre> <h3>Arbitrary class name</h3>
<p>In this case, the class names can be chosen by the end user. Each class has the same elements. For instance:</p>

<pre>  foo = foo_v
  [ A ]
  bar = bar_v1
  [ B ]
  bar = bar_v2
</pre>
<p>In this case, class &quot;A&quot; and class &quot;B&quot; do not use the same configuration class. The model has this structure:</p>

<pre> Root class
 |- leaf foo
 \- hash element my_class_holder
    |- key A (value is node of class_A)
    |  \- element-bar
    \- key B (value is node of class_A)
       \- element-bar
</pre>
<p>In this case, the &quot;my_class_holder&quot; name is specified in &quot;rw_config&quot; with &quot;store_class_in_hash&quot; parameter:</p>

<pre>    rw_config  =&gt; {
      backend =&gt; 'IniFile',
      config_dir =&gt; '/tmp',
      file  =&gt; 'foo.ini',
      store_class_in_hash =&gt; 'my_class_holder',
    }
</pre>
<p>Of course they are exceptions. For instance, in late &quot;Multistrap&quot;, the &quot;[General]&quot; INI class must be mapped to a specific node object. This can be specified with the &quot;section_map&quot; parameter:</p>

<pre>    rw_config  =&gt; }
       backend =&gt; 'IniFile',
       config_dir =&gt; '/tmp',
       file  =&gt; 'foo.ini',
       store_class_in_hash =&gt; 'my_class_holder',
       section_map =&gt; {
           General =&gt; 'general_node',
       }
    }
</pre>
<p>&quot;section_map&quot; can also map an INI class to the root node:</p>

<pre>    rw_config =&gt; {
      backend =&gt; 'ini_file',
      store_class_in_hash =&gt; 'sections',
      section_map =&gt; {
          General =&gt; '!'
      },
    }
</pre> <h2>Handle key value files</h2>
<p>This backend is able to handle simple configuration files where the values are written as key value pairs like:</p>

<pre> foo = bar
</pre>
<p>or</p>

<pre> foo: bar
</pre>
<p>The option &quot;assign_char&quot; is used to specify which character is used to assign a value in the file (white spaces are ignored). &quot;assign_char&quot; is &quot;&quot;=&quot;&quot; (the default) in the first example, and &quot;&quot;:&quot;&quot; in the second.</p>
<p>The &quot;assign_with&quot; is used to control how the file is written back. E.g:</p>

<pre> foo=bar   # the default
 foo= bar  # assign_with is &quot;= &quot;
 foo = bar # assign_with is &quot; = &quot;
 foo:bar   # assign_char is ':', assign_with is the default
 foo: bar  # assign_char is ':', assign_with is &quot;: &quot;
 foo : bar # assign_char is ':', assign_with is &quot; : &quot;
</pre> <h2>Methods</h2> <h3>read</h3>
<p>Of all parameters passed to this read call-back, only &quot;file_path&quot; is used. This parameter must be Path::Tiny object.</p>
<p>It can also be undef. In this case, &quot;read&quot; returns 0.</p>
<p>When a file is read, &quot;read&quot; returns 1.</p> <h3>write</h3>
<p>Of all parameters passed to this write call-back, only &quot;file_path&quot; is used. This parameter must be a Path::Tiny object.</p>
<p>&quot;write&quot; returns 1.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org); Krzysztof Tyszecki, (krzysztof.tyszecki at gmail dot com)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::BackendMgr, Config::Model::Backend::Any,</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

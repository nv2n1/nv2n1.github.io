---
title: "Config::Model::Manual::ModelCreationIntroduction(3)"
name: "config-model-manual-modelcreationintroduction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-manual-modelcreationintroduction/"
description: "Config::Model::Manual::ModelCreationIntroduction – Introduction to model creation with Config::Model"
---

<p>Config::Model::Manual::ModelCreationIntroduction – Introduction to model creation with Config::Model</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>Introduction</h2>
<p>This page describes how to write a simple configuration model. Creation of more complex models are described in Creating a model with advanced features.</p>
<p>Note that this document shows a lot of Perl data structure to highlight the content of a model. A Perl data structure is very similar to a JSON structure. The only thing you need to know are:</p>
<ul> <li>Curly braces &quot;{ ... }&quot; contain a dictionary of key, value pairs (a &quot;hash&quot; in Perl land))</li> <li>Square brackets &quot;[ ... ]&quot; contain a list of items (&quot;array&quot; or &quot;list&quot; in Perl land)</li>
</ul> <h2>Some definitions</h2>
<dl> 
<dt>configuration file</dt> 
<dd>Text file where configuration data are stored. This configuration file is used by an application -- the <i>target application</i></dd> 
<dt>configuration tree</dt> 
<dd>The semantic content of the configuration file stored in a tree representation</dd> 
<dt>configuration model</dt> 
<dd>Structure and constraints of the configuration tree. Like a schema for the configuration tree</dd> 
<dt>target application</dt> 
<dd>The application that uses the configuration file. The application can be of type &quot;system&quot; (i.e. the configuration file is located in &quot;/etc&quot;), &quot;user&quot; (i.e. the configuration file is located in a user directory like &quot;~/.config&quot;) or &quot;application&quot; (the configuration file is in or below the current directory)</dd> 
<dt>end user</dt> 
<dd>User of the target application</dd> 
<dt>application developer</dt> 
<dd>Target application developer</dd> 
<dt>model developer</dt> 
<dd>People developing the configuration model. Not necessarily the application developer</dd>
</dl> <h2>What is a configuration tree?</h2>
<p>Most configuration files are actually organized mostly as a tree structure. Depending on the syntax of the file, this structure may be obvious to see (e.g. for XML, Apache) or not so obvious (&quot;Xorg&quot; syntax, INI syntax).</p>
<p>For some files like &quot;approx.conf&quot; or &quot;adduser.conf&quot;, this tree structure is quite flat. It looks much like a rake than a tree, but still, it's a tree.</p>
<p>For instance, this &quot;approx.conf&quot;:</p>

<pre> $pdiffs     1
 $max_wait   14
 debian     http://ftp.fr.debian.org/debian
</pre>
<p>can have this tree representation:</p>

<pre> root
 |--pdiff=1
 |--max_wait=14
 `--distrib(debian)=http://ftp.fr.debian.org/debian
</pre>
<p>Other configuration files like &quot;apache2.conf&quot; or &quot;xorg.conf&quot; have a structure that look more like a tree.</p>
<p>For instance, consider this &quot;xorg.conf&quot; snippet:</p>

<pre> Section &quot;Device&quot;
    Identifier     &quot;Device0&quot;
    Driver         &quot;nvidia&quot;
 EndSection
 Section &quot;Screen&quot;
    Identifier     &quot;Screen0&quot;
    Device         &quot;Device0&quot;
    Option         &quot;AllowGLXWithComposite&quot; &quot;True&quot;
    Option         &quot;DynamicTwinView&quot; &quot;True&quot;
    SubSection     &quot;Display&quot;
        Depth       24
    EndSubSection
 EndSection
</pre>
<p>Knowing that Xorg.conf can have several Device or Screen sections identified by their &quot;Identifiers&quot;, the configuration can be represented in this tree as:</p>

<pre> root
 |--Device(Device0)
 |  `--Driver=nvidia
 `--Screen(Screen0)
    |--Device=Device0
    |--Option
    |  |--AllowGLXWithComposite=True
    |  `--DynamicTwinView=True
    `--Display
       `--Depth=24
</pre>
<p>One may argue that some &quot;Xorg&quot; parameter refer to others (i.e.&quot;Device&quot; and &quot;Monitor&quot; value in &quot;Screen&quot; section) and so they cannot be represented as a tree. That's right, there are some more complex relations that are added to the tree structure. This will be covered in more details when dealing with complex models.</p>
<p>In some other case, the structure of a tree is not fixed. For instance, &quot;Device&quot; options in &quot;Xorg.conf&quot; are different depending on the value of the &quot;Device Driver&quot;. In this case, the structure of the configuration tree must be adapted (morphed) depending on a parameter value.</p>
<p>Just like XML data can have Schema to validate their content, the configuration tree structure needs to have its own schema to validate its content. Since the tree structure cannot be represented as a static tree without reference, XML like schema are not enough to validate configuration data.</p>
<p>Config::Model provides a kind of schema for configuration data that takes care of the cross references mentioned above and of the dynamic nature of the configuration tree required for &quot;Xorg&quot; (and others).</p> <h2>What is a model?</h2>
<p>A configuration model defines the configuration tree structure:</p>
<ul> <li>A model defines one or more configuration class</li> <li>At least one class is required to define the configuration tree root</li> <li>Each class contains several elements. An element can be:</li>
</ul> <ul> <li>A leaf to represent one configuration parameter</li> <li>A list of hash of leaves to represent several parameter</li> <li>A node to hold a node of a configuration tree</li> <li>A list or hash of nodes</li>
</ul> 
<p>These basic relations enable to define the main parts of a configuration tree.</p>
<p>If we refer to the &quot;approx.conf&quot; example mentioned above, one only class is required (let's say the &quot;Approx&quot; class). This class must contain (see approx.conf man page):</p>
<ul> <li>A boolean leaf for &quot;pdiff&quot; (1 if not specified)</li> <li>An integer leaf for &quot;max_wait&quot; (10 seconds unless specified otherwise)</li> <li>A hash of string leaves for &quot;distrib&quot; (no default).</li>
</ul>
<p>A configuration model is stored this way by Config::Model:</p>

<pre> {
  name =&gt; 'Approx',
  element =&gt; [
      pdiffs =&gt; {
          type =&gt; 'leaf',
          value_type =&gt; 'boolean',
          upstream_default =&gt; '1'
      },
      max_wait =&gt; {
          type =&gt; 'leaf',
          value_type =&gt; 'integer',
          upstream_default =&gt; '10'
      },
      distributions =&gt; {
          type =&gt; 'hash',
          index_type =&gt; 'string' ,
          cargo =&gt; {
              value_type =&gt; 'uniline',
              type =&gt; 'leaf',
          },
      }
   ]
 }
</pre>
<p>The &quot;Xorg&quot; example leads to a slightly more complex model with several classes:</p>
<ul> <li>&quot;Xorg&quot; (root class)</li> <li>&quot;Xorg::Device&quot;</li> <li>&quot;Xorg::Screen&quot;</li> <li>&quot;Xorg::Screen::Option&quot; for the Screen options</li> <li>&quot;Xorg::Screen::Display&quot; for the&quot;Display&quot; subsection</li>
</ul>
<p>The root class is declared this way:</p>

<pre> {
  name =&gt; 'Xorg',
  element =&gt; [
              Device =&gt; {
                         type =&gt; 'hash',
                         index_type =&gt; 'string'
                         cargo =&gt; {
                                    type =&gt; 'node',
                                    config_class_name =&gt; 'Xorg::Device'
                                  },
                        },
              Screen =&gt; {
                         type =&gt; 'hash',
                         index_type =&gt; 'string'
                         cargo =&gt; {
                                   type =&gt; 'node',
                                   config_class_name =&gt; 'Xorg::Screen'
                                  },
                        },
           ]
 }
</pre>
<p>The&quot;Xorg::Screen&quot; class is:</p>

<pre> {
  name =&gt; 'Xorg::Screen',
  element =&gt; [
               Device =&gt; {
                           type' =&gt; 'leaf',
                           value_type =&gt; 'uniline',
                         },
               Display =&gt; {
                            type =&gt; 'hash',
                            index_type =&gt; 'integer'
                            cargo =&gt; {
                                       type =&gt; 'node',
                                       config_class_name =&gt; 'Xorg::Screen::Display'
                                     },
                          }
              Option =&gt; {
                          type =&gt; 'node',
                          config_class_name =&gt; 'Xorg::Screen::Option'
                        },
              ]
  }
</pre>
<p>It's now time to detail how the elements of a class are constructed.</p> <h2>Model analysis</h2>
<p>To define the required configuration classes, you should read the documentation of the target application to :</p>
<ul> <li>Find the structure of the configuration tree</li> <li>Identify configuration parameters, their constraints and relations</li>
</ul>
<p>Last but not least, you should also find several valid examples of your application configuration. These examples can be used as non-regression tests and to verify that the application documentation was understood.</p> <h2>Model declaration</h2> <h3>Configuration class declaration</h3>
<p>Since writing the data structure shown below is not fun (even with Perl), you are encouraged to use the model editor provided by cme using &quot;cme meta edit&quot; command (provided by Config::Model::Itself). This commands provides a GUI to create or update your model.</p>
<p>When saving, &quot;cme&quot; writes the data structure in the correct directory.</p> <h3>Configuration class declaration (the hard way)</h3>
<p>In summary, configuration documentation is translated in a format usable by Config::Model:</p>
<ul> <li>The structure is translated into configuration classes</li> <li>Configuration parameters are translated into elements</li> <li>Constraints are translated into element attributes</li>
</ul>
<p>All models files must be written in a specific directory. For instance, for model &quot;Xorg&quot;, you must create &quot;./lib/Config/Model/models/Xorg.pl&quot;. Other classes like &quot;Xorg::Screen&quot; can be stored in their own file &quot;./lib/Config/Model/models/Xorg/Screen.pl&quot; or included in &quot;Xorg.pl&quot;</p>
<p>A model file is a Perl file containing an array for hash ref. Each Hash ref contains a class declaration:</p>

<pre> [ { name =&gt; 'Xorg', ... } , { name =&gt; 'Xorg::Screen', ... } ] ;
</pre>
<p>A class can have the following parameters:</p>
<ul> <li>name: mandatory name of the class</li> <li>class_description: Description of the configuration class.</li> <li>generated_by: Mention with a descriptive string if this class was generated by a program. This parameter is currently reserved for &quot;Config::Model::Itself&quot; model editor.</li> <li>include: Include element description from another class.</li>
</ul>
<p>For more details, see &quot;Configuration_Model&quot; in Config::Model.</p>
<p>For instance:</p>

<pre> $ cat lib/Config/Model/models/Xorg.pl
 [
   {
     name =&gt; 'Xorg',
     class_description =&gt; 'Top level Xorg configuration.',
     include =&gt; [ 'Xorg::ConfigDir'],
     element =&gt; [
                 Files =&gt; {
                           type =&gt; 'node',
                           description =&gt; 'File pathnames',
                           config_class_name =&gt; 'Xorg::Files'
                          },
                 # snip
                ]
   },
   {
     name =&gt; 'Xorg::DRI',
     element =&gt; [
                 Mode =&gt; {
                          type =&gt; 'leaf',
                          value_type =&gt; 'uniline',
                          description =&gt; 'DRI mode, usually set to 0666'
                         }
                ]
   }
 ];
</pre> <h3>Common attributes for all elements</h3>
<p>This first set of attributes helps the user by providing guidance (with &quot;level&quot; and &quot;status&quot;) and documentation (&quot;summary&quot; and &quot;description&quot;).</p>
<p>All elements (simple or complex) can have the following attributes:</p>
<ul> <li>&quot;description&quot;: full length description of the attribute</li> <li>&quot;summary&quot;: one line summary of the above description</li> <li>&quot;level&quot;: is &quot;important&quot;, &quot;normal&quot; or &quot;hidden&quot;. The level is used to set how configuration data is presented to the user in browsing mode. Important elements are shown to the user no matter what. hidden elements are explained with the warp notion.</li> <li>&quot;status&quot;: is &quot;obsolete&quot;, &quot;deprecated&quot; or &quot;standard&quot; (default). Warnings are shown when using a deprecated element and an exception is raised when an obsolete element is used.</li>
</ul>
<p>See &quot;Configuration_class&quot; in Config::Model for details.</p> <h3>Leaf elements</h3>
<p>Leaf element is the most common type to represent configuration data. A leaf element represents a specific configuration parameter.</p>
<p>In more details, a leaf element have the following attributes (See &quot;Value_model_declaration&quot; in Config::Model::Value doc):</p>
<dl> 
<dt>type</dt> 
<dd>Set to &quot;leaf&quot; (mandatory)</dd> 
<dt>value_type</dt> 
<dd>Either &quot;boolean&quot;, &quot;integer&quot;, &quot;number&quot;, &quot;enum&quot;, &quot;string&quot;, &quot;uniline&quot; (i.e. a string without &quot;\n&quot;) (mandatory)</dd> 
<dt>min</dt> 
<dd>Minimum value (for &quot;integer&quot; or &quot;number&quot;)</dd> 
<dt>max</dt> 
<dd>Maximum value (for &quot;integer&quot; or &quot;number&quot;)</dd> 
<dt>choice</dt> 
<dd>Possible values for an enum</dd> 
<dt>mandatory</dt> 
<dd>Whether the value is mandatory or not</dd> 
<dt>default</dt> 
<dd>Default value that must be written in the configuration file</dd> 
<dt>upstream_default</dt> 
<dd>Default value that is known by the target application and thus does not need to be written in the configuration file.</dd>
</dl>
<p>To know which attributes to use, you should read the documentation of the target application.</p>
<p>For instance, &quot;AddressFamily&quot; parameter (<b><a href="/docs/linux/man/5-sshd_config/">sshd_config</a></b>(5)) is specified with: <i>Specifies which address family should be used by </i><b><i>sshd</i></b><i>(8).</i> <i>Valid arguments are &quot;any&quot;, &quot;inet&quot; (use IPv4 only), or &quot;inet6&quot; (use</i> <i>IPv6 only). The default is &quot;any&quot;.</i></p>
<p>For Config::Model, &quot;AddressFamily&quot; is a type &quot;leaf&quot; element, value_type &quot;enum&quot; and the application falls back to &quot;any&quot; if this parameter is left blank in &quot;sshd_config&quot; file.</p>
<p>Thus the model of this element is :</p>

<pre> AddressFamily =&gt; {
   type             =&gt; 'leaf',
   value_type       =&gt; 'enum',
   upstream_default =&gt; 'any',
   description      =&gt; 'Specifies which address family should be used by sshd(8).',
   choice           =&gt; [ 'any', 'inet', 'inet6' ]
 }
</pre> <h3>Simple list or hash element</h3>
<p>Some configuration parameters are in fact a list or a hash of parameters. For instance, &quot;approx.conf&quot; can feature a list of remote repositories:</p>

<pre> # remote repositories
 debian     http://ftp.fr.debian.org/debian
 multimedia http://www.debian-multimedia.org
</pre>
<p>These repositorie URLs must be stored as a hash where the key is <i>debian</i> or <i>multimedia</i> and the associated value is a URL. But this hash must have something which is not explicit in &quot;approx.conf&quot; file: a parameter name. Approx man page mentions that: <i>The name/value pairs [not beginning with '$' are used to map distribution names to remote repositories.</i>. So let's use &quot;distribution&quot; as a parameter name.</p>
<p>The example is stored this way in the configuration tree:</p>

<pre> root
 |--distribution(debian)=http://ftp.fr.debian.org/debian
 `--distribution(multimedia)=http://www.debian-multimedia.org
</pre>
<p>The model needs to declare that &quot;distribution&quot; is:</p>
<ul> <li>a type &quot;hash&quot; parameter</li> <li>the hash key is a string</li> <li>the values of the hash are of type &quot;leaf&quot; and value_type &quot;uniline&quot;</li>
</ul>

<pre> distribution =&gt; {
                   type =&gt; 'hash',
                   index_type =&gt; 'string',
                   cargo =&gt; {
                              type =&gt; 'leaf',
                              value_type =&gt; 'uniline',
                            },
                   summary =&gt; 'remote repositories',
                   description =&gt; 'The other name/value pairs are ...',
                 }
</pre>
<p>For more details on list and hash elements, see hash or list model declaration man page.</p> <h3>node element</h3>
<p>A node element is necessary if the configuration file has more than a list of variable. In this case, the tree is deeper than a rake and a node element if necessary to provide a new node within the tree.</p>
<p>In the Xorg example above, the options of &quot;Xorg::Screen&quot; need their own sub-branch in the tree:</p>

<pre> Screen(Screen0)
   `--Option
      |--AllowGLXWithComposite=True
      `--DynamicTwinView=True
</pre>
<p>For this, a new dedicated class is necessary&gt;Xorg::Screen::Option&gt; (see its declaration above). This new class must be tied to the Screen class with a node element.</p>
<p>A node element has the following parameters:</p>
<ul> <li>type (set to &quot;node&quot;)</li> <li>the name of the configuration class name (&gt;config_class_name&gt;)</li>
</ul>
<p>So the &quot;Option&quot; node element is declared with:</p>

<pre> Option =&gt; {
             type =&gt; 'node',
             config_class_name =&gt; 'Xorg::Screen::Option'
           },
</pre> <h3>Hash or list of nodes</h3>
<p>Some configuration files can feature a set of rather complex configuration entities. For instance &quot;Xorg.pl&quot; can feature several Screen or Device definitions. These definitions are identified by the &quot;Identifier&quot; parameter:</p>

<pre> Section &quot;Device&quot;
   Identifier     &quot;Device0&quot;
   Driver         &quot;nvidia&quot;
   BusID          &quot;PCI:3:0:1&quot;
 EndSection
 Section &quot;Screen&quot;
   Identifier     &quot;Screen0&quot;
   Device         &quot;Device0&quot;
   DefaultDepth    24
 EndSection
</pre>
<p>The Xorg configuration tree features 2 elements (Screen and Device) that use the Identifier parameters as hash keys:</p>

<pre> root
 |--Device(Device0)
 |  |--Driver=nvidia
 |  `--BusId=PCI:3:0:1
 `--Screen(Screen0)
    |--Device=Device0
    `--DefaultDepth=24
</pre>
<p>And the Xorg model must define these 2 parameters as &quot;hash&quot;. The cargo of this hash is of type &quot;node&quot; and refers to 2 different configuration classes, one for &quot;Device&quot; (&quot;Xorg::Device&quot;) and one for &quot;Screen&quot; (&quot;Xorg::Screen&quot;):</p>

<pre> {
 name =&gt; 'Xorg',
 element =&gt; [
             Device =&gt; {
                        type =&gt; 'hash',
                        index_type =&gt; 'string'
                        cargo =&gt; {
                                   type =&gt; 'node',
                                   config_class_name =&gt; 'Xorg::Device'
                                 },
                       },
             Screen =&gt; {
                        type =&gt; 'hash',
                        index_type =&gt; 'string'
                        cargo =&gt; {
                                  type =&gt; 'node',
                                  config_class_name =&gt; 'Xorg::Screen'
                                 },
                       },
          ]
 }
</pre> <h2>Configuration wizard</h2>
<p>Both Perl/Tk and Curses interfaces feature a configuration wizard generated from a configuration model.</p>
<p>The wizard works by exploring the configuration tree and stopping on each <i>important</i> element and on each error (mostly missing mandatory parameter).</p>
<p>When designing a model, you have to ponder for each element:</p>
<dl> 
<dt>•</dt> 
<dd>The importance level of the parameter (important, normal or hidden). &quot;level&quot; is used to set how configuration data is presented to the user in wizard and browsing mode. Important elements are shown in the wizard. hidden elements are explained with the warp notion in Creating a model with advanced features.</dd>
</dl> <h2>Reading configuration files</h2>
<p>Once the model is specified, Config::Model can generate a nice user interface, but there's still no way to load or write the configuration file.</p>
<p>For Config::Model to read the file, the model designer must declare in the model how to read and write the file (the read/write backend).</p>
<p>The read/write functionality is provided by a class inheriting &quot;Config::Model::Backend::Any&quot; class like &quot;Config::Model::Backend::IniFile&quot;</p>
<p>The name of the backend parameter must match the backend class name without &quot;Config::Model::Backend&quot;. As syntactic sugar, lower case backend name are transformed into upper case to match the backend class name.</p>
<p>E.g.</p>

<pre> Yaml -&gt; Config::Model::Backend::Yaml
 plain_file -&gt; Config::Model::Backend::PlainFile
 ini_file -&gt; Config::Model::Backend::IniFile
</pre>
<p>With the backend name, the following parameters must be defined:</p>
<dl> 
<dt>config_dir</dt> 
<dd>The configuration directory</dd> 
<dt>file</dt> 
<dd>Config file name (optional). defaults to &quot;&lt;config_class_name&gt;.[pl|ini|cds]&quot;</dd>
</dl>

<pre>   rw_config  =&gt; { backend    =&gt; 'ini_file' ,
                   config_dir =&gt; '/etc/cfg_dir',
                   file       =&gt; 'cfg_file.ini',
                 },
</pre>
<p>See Config::Model::Backend::IniFile for details</p>
<p>Note that these parameters can also be set with the graphical configuration model editor (&quot;cme meta edit&quot;).</p>
<p>&quot;rw_config&quot; can also have custom parameters that are passed verbatim to &quot;Config::Model::Backend::Foo&quot; methods:</p>

<pre>  rw_config  =&gt; {
     backend    =&gt; 'my_backend',
     config_dir =&gt; '/etc/cfg_dir',
     my_param   =&gt; 'my_value',
  }
</pre>
<p>This &quot;Config::Model::Backend::MyBackend&quot; class is expected to inherit Config::Model::Backend::Any and provide the following methods:</p>
<dl> 
<dt>new</dt> 
 
<dt>read</dt> 
 
<dt>write</dt> 

</dl>
<p>Their signatures are explained in Config::Model::BackendMgr doc on plugin backends</p> <h2>SEE ALSO</h2>
<ul> <li>More complex models: Config::Model::Manual::ModelCreationAdvanced</li> <li>Config::Model::Manual::ModelForUpgrade: Writing a model for configuration upgrades</li> <li>Configuration upgrades within Debian packages &lt;http://wiki.debian.org/PackageConfigUpgrade&gt;</li>
</ul> <h2>Feedback welcome</h2>
<p>Feel free to send comments and suggestion about this page at</p>

<pre> config-model-users at lists dot sourceforge dot net.
</pre> <h2>AUTHORS</h2>
<p>Dominique Dumont &lt;ddumont at cpan.org&gt;</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

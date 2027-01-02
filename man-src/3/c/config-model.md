---
title: "Config::Model(3)"
name: "config-model"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model/"
description: "Config::Model – a framework to validate, migrate and edit configuration files"
---

<p>Config::Model – a framework to validate, migrate and edit configuration files</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<h3>Perl program to use an existing model</h3><pre><code> use Config::Model qw(cme);
 # load, modify and save popcon configuration file
 cme('popcon')-&gt;modify("PARTICIPATE=yes");</code></pre><h3>Command line to use an existing model</h3><pre><code> # with App::Cme
 cme modify popcon 'PARTICIPATE=yes'</code></pre><h3>Perl program with a custom model</h3><pre><code> use Config::Model;
 # create new Model object
 my $model = Config::Model-&gt;new() ; # Config::Model object
 # create config model. A more complex model should be stored in a
 # file in lib/Config/Model/models. Then, run cme as explained below
 $model -&gt;create_config_class (
   name =&gt; "MiniModel",
   element =&gt; [
     foo =&gt; { type =&gt; 'leaf', value_type =&gt; 'uniline' },
     bar =&gt; '*foo',
     baz =&gt; '*foo',
   ],
   rw_config =&gt; {
     backend =&gt; 'IniFile',
     auto_create =&gt; 1,
     config_dir =&gt; '.',
     file =&gt; 'mini.ini',
   }
 ) ;
 # create instance (Config::Model::Instance object)
 my $instance = $model-&gt;instance (root_class_name =&gt; 'MiniModel');
 # get configuration tree root
 my $cfg_root = $instance -&gt; config_root ; # C::M:Node object
 # load some dummy data
 $cfg_root -&gt; load("bar=BARV foo=FOOV baz=BAZV") ;
 # write new ini file
 $instance -&gt; write_back;
 # now look for new mini.ini file un current directory</code></pre><h3>Create a new model file and use it</h3><pre><code> $ mkdir -p lib/Config/Model/models/
 $ echo "[ { name =&gt; 'MiniModel', \
             element =&gt; [ foo =&gt; { type =&gt; 'leaf', value_type =&gt; 'uniline' }, qw/bar *foo baz *foo/], \
             rw_config =&gt; { backend =&gt; 'IniFile', auto_create =&gt; 1, \
                            config_dir =&gt; '.', file =&gt; 'mini.ini', \
                          } \
           } \
         ] ; " &gt; lib/Config/Model/models/MiniModel.pl
 # require App::Cme
 $ cme modify -try MiniModel -dev bar=BARV foo=FOOV baz=BAZV
 $ cat mini.ini</code></pre><p>Note that model creation is easier running "cme meta edit" with App::Cme and Config::Model::Itself.</p><h2>DESCRIPTION</h2>
<p>Config::Model enables a project developer to provide an interactive configuration editor (graphical, curses based or plain terminal) to users.</p>
<p>To provide these tools, Config::Model needs:</p>
<ul> <li>A description of the structure and constraints of the project's configuration (fear not, a GUI is available with App::Cme to create this structure)</li> <li>A module to read and write configuration data (aka a backend class).</li>
</ul>
<p>With the elements above, Config::Model generates interactive configuration editors (with integrated help and data validation). These editors can be graphical (with Config::Model::TkUI), curses based (with Config::Model::CursesUI) or based on ReadLine.</p>
<p>Smaller models targeted for configuration upgrades can also be created:</p>
<ul> <li>only upgrade and migration specifications are required</li> <li>unknown parameters can be accepted</li>
</ul>
<p>A command line is provided to perform configuration upgrade with a single command.</p> <h3>How does this work ?</h3>
<p>Using this project, a typical configuration editor/validator/upgrader is made of 3 parts :</p>

<pre>  GUI &lt;--------&gt; |---------------|
  CursesUI &lt;---&gt; | |---------|   |
                 | | Model   |   |
  ShellUI &lt;----&gt; | |---------|   |&lt;-----read-backend------- |-------------|
                 |               |----write-backend-------&gt; | config file |
  FuseUI &lt;-----&gt; | Config::Model |                          |-------------|
                 |---------------|
</pre>
<dl> 
<dt>1.</dt> 
<dd>A reader and writer that parse the configuration file and transform its data into a tree representation within Config::Model. The values contained in this configuration tree can be written back in the configuration file(s).</dd> 
<dt>2.</dt> 
<dd>A validation engine which is in charge of validating the content and structure of configuration stored in the configuration tree. This validation engine follows the structure and constraint declared in a configuration model. This model is a kind of schema for the configuration tree.</dd> 
<dt>3.</dt> 
<dd>A user interface to modify the content of the configuration tree. A modification is validated immediately by the validation engine.</dd>
</dl>
<p>The important part is the configuration model used by the validation engine. This model can be created or modified with a graphical editor (Config::Model::Iself).</p> <h2>Question you may ask yourself</h2> <h3>Don't we already have some configuration validation tools ?</h3>
<p>You're probably thinking of tools like webmin. Yes, these tools exist and work fine, but they have their set of drawbacks.</p>
<p>Usually, the validation of configuration data is done with a script which performs semantic validation and often ends up being quite complex (e.g. 2500 lines for Debian's xserver-xorg.config script which handles &quot;xorg.conf&quot; file).</p>
<p>In most cases, the configuration model is expressed in instructions (whatever programming language is used) and interspersed with a lot of processing to handle the actual configuration data.</p> <h3>What's the advantage of this project ?</h3>
<p>Config::Model projects provide a way to get a validation engine where the configuration model is completely separated from the actual processing instructions.</p>
<p>A configuration model can be created and modified with the graphical interface provide by Config::Model::Itself. The model is saved in a declarative form (currently, a Perl data structure). Such a model is easier to maintain than a lot of code.</p>
<p>The model specifies:</p>
<ul> <li>The structure of the configuration data (which can be queried by generic user interfaces)</li> <li>The properties of each element (boundaries check, integer or string, enum like type, default value ...)</li> <li>The on-line help</li>
</ul>
<p>So, in the end:</p>
<ul> <li>Maintenance and evolution of the configuration content is easier</li> <li>User sees a *common* interface for *all* programs using this project.</li> <li>Upgrade of configuration data is easier and sanity check is performed during the upgrade.</li> <li>Audit of configuration is possible to check what was modified by the user compared to default values</li>
</ul> <h3>What about the user interface ?</h3>
<p>Config::Model interface can be:</p>
<ul> <li>a shell-like interface (plain or based on Term::ReadLine).</li> <li>Graphical with Config::Model::TkUI (Perl/Tk interface).</li> <li>based on curses with Config::Model::CursesUI. This interface can be handy if your X server is down.</li> <li>Through a virtual file system where every configuration parameter is mapped to a file. (Linux only)</li>
</ul>
<p>All these interfaces are generated from the configuration model.</p>
<p>And configuration model can be created or modified with a graphical user interface (with &quot;cme meta edit&quot; once Config::Model::Itself is installed)</p> <h3>What about configuration data storage ?</h3>
<p>Since the syntax of configuration files vary wildly form one application to another, people who want to use this framework may have to provide a dedicated parser/writer.</p>
<p>To help with this task, this project provides writer/parsers for common format: INI style file and perl file. With the additional Config::Model::Backend::Augeas, Augeas library can be used to read and write some configuration files. See http://augeas.net for more details.</p> <h3>Is there an example of a configuration model ?</h3>
<p>The &quot;example&quot; directory contains a configuration model example for &quot;/etc/fstab&quot; file. This example includes a small program that use this model to show some ways to extract configuration information.</p> <h2>Mailing lists</h2>
<p>For more question, please send a mail to:</p>

<pre> config-model-users at lists.sourceforge.net
</pre> <h2>Suggested reads to start</h2> <h3>Beginners</h3>
<ul> <li>Config::Model::Manual::ModelCreationIntroduction</li> <li>Config::Model::Cookbook::CreateModelFromDoc</li>
</ul> <h3>Advanced</h3>
<ul> <li>Config::Model::models::Itself::Class: This doc and its siblings describes all parameters available to create a model. These are the parameters available in the GUI launched by &quot;cme meta edit&quot; command.</li> <li>Config::Model::Manual::ModelCreationAdvanced</li>
</ul> <h3>Masters</h3>
<p>use the source, Luke</p> <h2>STOP</h2>
<p>The documentation below is quite detailed and is more a reference doc regarding &quot;Config::Model&quot; class.</p>
<p>For an introduction to model creation, please check: Config::Model::Manual::ModelCreationIntroduction</p> <h2>Storage backend, configuration reader and writer</h2>
<p>See Config::Model::BackendMgr for details</p> <h2>Validation engine</h2>
<p>&quot;Config::Model&quot; provides a way to get a validation engine from a set of rules. This set of rules is called the configuration model.</p> <h2>User interface</h2>
<p>The user interface uses some parts of the API to set and get configuration values. More importantly, a generic user interface needs to analyze the configuration model to be able to generate at run-time relevant configuration screens.</p>
<p>A command line interface is provided in this module. Curses and Tk interfaces are provided by Config::Model::CursesUI and Config::Model::TkUI.</p> <h2>Constructor</h2>
<pre> my $model = Config::Model -&gt; new ;
</pre>
<p>creates an object to host your model.</p> <h3>Constructor parameters</h3>
<dl> 
<dt>log_level</dt> 
<dd>Specify minimal log level. Default is &quot;WARN&quot;. Can be &quot;INFO&quot;, &quot;DEBUG&quot; or &quot;TRACE&quot; to get more logs. Can also be &quot;ERROR&quot; to get less traces. <p>This parameter is used to override the log level specified in log configuration file.</p> </dd>
</dl> <h2>Configuration Model</h2> <h3>Configuration Model structure</h3>
<p>To validate a configuration tree, we must create a configuration model that defines all the properties of the validation engine you want to create.</p>
<p>The configuration model is expressed in a declarative form (i.e. a Perl data structure which should be easier to maintain than a lot of code)</p>
<p>Each configuration class may contain a set of:</p>
<ul> <li>node elements that refer to another configuration class</li> <li>value elements that contain actual configuration data</li> <li>list or hash elements that also contain several node or value elements</li>
</ul>
<p>The structure of your configuration tree is shaped by the a set of configuration classes that are used in node elements,</p>
<p>The structure of the configuration data must be based on a tree structure. This structure has several advantages:</p>
<ul> <li>Unique path to get to a node or a leaf.</li> <li>Simpler exploration and query</li> <li>Simple hierarchy. Deletion of configuration items is simpler to grasp: when you cut a branch, all the leaves attached to that branch go down.</li>
</ul>
<p>But using a tree has also some drawbacks:</p>
<ul> <li>A complex configuration cannot be mapped on a tree. Some more relation between nodes and leaves must be added.</li> <li>A configuration may actually be structured as a graph instead as a tree (for instance, any configuration that maps a service to a resource). The graph relation must be decomposed in a tree with special <i>reference</i> relations that complete the tree to form a graph. See &quot;Value Reference&quot; in Config::Model::Value</li>
</ul>
<p>Note: a configuration tree is a tree of objects. The model is declared with classes. The classes themselves have relations that closely match the relation of the object of the configuration tree. But the class need not to be declared in a tree structure (always better to reuse classes). But they must be declared as a DAG (directed acyclic graph). See also Directed acyclic graph on Wikipedia &lt;http://en.wikipedia.org/wiki/Directed_acyclic_graph&quot;&gt;More on DAGs&gt;</p> <h3>Configuration Model declaration</h3>
<p>Each configuration class declaration specifies:</p>
<ul> <li>The &quot;name&quot; of the class (mandatory)</li> <li>A &quot;class_description&quot; used in user interfaces (optional)</li> <li>Optional include specification to avoid duplicated declaration of elements.</li> <li>The class elements (usually matching configuration parameters)</li>
</ul>
<p>Each element specifies:</p>
<ul> <li>First and foremost, the type of the element (mostly &quot;leaf&quot;, or &quot;node&quot;)</li> <li>The properties of each element (boundaries, check, integer or string, enum like type ...)</li> <li>The default values of parameters (if any)</li> <li>Whether the parameter is mandatory</li> <li>On-line help (for each parameter or value of parameter)</li>
</ul>
<p>&quot;Configuration class declaration&quot; in Config::Model::Node provides more details on how to declare a configuration class.</p>
<p>Example:</p>

<pre> $ cat lib/Config/Model/models/Popcon.pl
 use strict;
 use warnings;
 return [
   {
     'name' =&gt; 'PopCon',
     'author' =&gt; ['Dominique Dumont'],
     'copyright' =&gt; ['2010,2011 Dominique Dumont'],
     'license' =&gt; 'LGPL2',
     'element' =&gt; [
       'PARTICIPATE',
       {
         'description' =&gt; 'If you don\'t want to participate [...]',
         'type' =&gt; 'leaf',
         'upstream_default' =&gt; '0',
         'value_type' =&gt; 'boolean',
         'write_as' =&gt; ['no', 'yes']
       },
       'ENCRYPT',
       {
         'choice' =&gt; ['no', 'maybe', 'yes'],
         'description' =&gt; 'encrypt popcon submission.',
         'help' =&gt; {
           'maybe' =&gt; 'encrypt if gpg is available',
           'yes' =&gt; 'try to encrypt and fail if gpg is not available'
         },
         'summary' =&gt; 'support for encrypted submissions',
         'type' =&gt; 'leaf',
         'upstream_default' =&gt; 'no',
         'value_type' =&gt; 'enum'
       },
       # [etc ...]
     ],
     'rw_config' =&gt; {
       'backend' =&gt; 'ShellVar',
       'config_dir' =&gt; '/etc',
       'file' =&gt; 'popularity-contest.conf'
     }
   }
 ];
</pre> <h2>Configuration instance methods</h2>
<p>A configuration instance is created from a model and is the starting point of a configuration tree.</p> <h3>instance</h3>
<p>An instance must be created with a model name (using the root class name) or an application name (as shown by &quot;cme &quot;list&quot;&quot; command).</p>
<p>For example:</p>

<pre> my $model = Config::Model-&gt;new() ;
 $model-&gt;instance( application =&gt; 'approx');
</pre>
<p>Or:</p>

<pre> my $model = Config::Model-&gt;new() ;
 # note that the model class is slightly different compared to
 # application name
 $model-&gt;instance( root_class_name =&gt; 'Approx');
</pre>
<p>A custom configuration class can also be used with &quot;root_class_name&quot; parameter:</p>

<pre> my $model = Config::Model-&gt;new() ;
 # create_config_class is described below
 $model -&gt;create_config_class (
   name =&gt; &quot;SomeRootClass&quot;,
   element =&gt; [ ...  ]
 ) ;
 # instance name is 'default'
 my $inst = $model-&gt;instance (root_class_name =&gt; 'SomeRootClass');
</pre>
<p>You can create several separated instances from a model using &quot;name&quot; option:</p>

<pre> # instance name is 'default'
 my $inst = $model-&gt;instance (
   root_class_name =&gt; 'SomeRootClass',
   name            =&gt; 'test1'
 );
</pre>
<p>Usually, model files are loaded automatically using a path matching &quot;root_class_name&quot; (e.g. configuration class &quot;Foo::Bar&quot; is stored in &quot;Foo/Bar.pl&quot;. You can choose to specify the file containing the model with &quot;model_file&quot; parameter. This is mostly useful for tests.</p>
<p>The &quot;instance&quot; method can also retrieve an instance that has already been created:</p>

<pre> my $inst = $model-&gt;instance( name =&gt; 'test1' );
</pre> <h3>get_instance</h3>
<p>Retrieve an existing instance using its name.</p>

<pre> my $inst = $model-&gt;get_instance('test1' );
</pre> <h3>has_instance</h3>
<p>Check if an instance name already exists</p>

<pre>  my $maybe = $model-&gt;has_instance('test1');
</pre> <h3>delete_instance</h3>
<p>Delete an instance.</p> <h3>cme</h3>
<p>This method is syntactic sugar for short program. It creates a new &quot;Config::Model&quot; object and returns a new instance.</p>
<p>&quot;cme&quot; arguments are passed to &quot;instance&quot; method, except &quot;force-load&quot;.</p>
<p>Like cme command, &quot;cme&quot; functions accepts &quot;force-load&quot; parameters. When this argument is true, the instance is created with &quot;&lt;check =&quot; 'no'&gt;&gt;. Hence bad values are stored in &quot;cme&quot; and must be corrected before saving back the data.</p> <h2>Configuration class</h2>
<p>A configuration class is made of series of elements which are detailed in Config::Model::Node.</p>
<p>Whatever its type (node, leaf,... ), each element of a node has several other properties:</p>
<dl> 
<dt>class_description</dt> 
<dd>Description of the configuration class. This description is used while generating user interfaces.</dd> 
<dt>generated_by</dt> 
<dd>Mention with a descriptive string if this class was generated by a program. This parameter is currently reserved for Config::Model::Itself model editor.</dd> 
<dt>include</dt> 
<dd>Include element description from another class.  <pre>  include =&gt; 'AnotherClass' ,
    </pre> <p>or</p>  <pre>  include =&gt; [qw/ClassOne ClassTwo/]
    </pre> <p>In a configuration class, the order of the element is important. For instance if &quot;foo&quot; is warped by &quot;bar&quot;, you must declare &quot;bar&quot; element before &quot;foo&quot;.</p> <p>When including another class, you may wish to insert the included elements after a specific element of your including class:</p>  <pre>  # say AnotherClass contains element xyz
  include =&gt; 'AnotherClass' ,
  include_after =&gt; &quot;foo&quot; ,
  element =&gt; [ bar =&gt; ... , foo =&gt; ... , baz =&gt; ... ]
    </pre> <p>Now the element of your class are:</p>  <pre>  ( bar , foo , xyz , baz )
    </pre> <p>Note that include may not clobber an existing element.</p> </dd> 
<dt>include_backend</dt> 
<dd>Include read/write specification from another class.  <pre>  include_backend =&gt; 'AnotherClass' ,
    </pre> <p>or</p>  <pre>  include_backend =&gt; [qw/ClassOne ClassTwo/]
    </pre> </dd>
</dl>
<p>Note that include may not clobber an existing read/write specification.</p> <h3>create_config_class</h3>
<p>This method creates configuration classes. The parameters are described above and are forwarded to Config::Model::Node constructor. See &quot;Configuration class declaration&quot; in Config::Model::Node for more details on configuration class parameters.</p>
<p>Example:</p>

<pre>  my $model = Config::Model -&gt; new ;
  $model-&gt;create_config_class
  (
   config_class_name =&gt; 'SomeRootClass',
   description       =&gt; [ X =&gt; 'X-ray' ],
   level             =&gt; [ 'tree_macro' =&gt; 'important' ] ,
   class_description =&gt; &quot;SomeRootClass description&quot;,
   element           =&gt; [ ... ]
  ) ;
</pre>
<p>For convenience, &quot;level&quot; and &quot;description&quot; parameters can also be declared within the element declaration:</p>

<pre>  $model-&gt;create_config_class
  (
   config_class_name =&gt; 'SomeRootClass',
   class_description =&gt; &quot;SomeRootClass description&quot;,
   'element' =&gt; [
     tree_macro =&gt; { level =&gt; 'important'},
     X          =&gt; { description =&gt; 'X-ray', } ,
   ]
  ) ;
</pre> <h2>Load predeclared model</h2>
<p>You can also load predeclared model.</p> <h3>load( &lt;model_name&gt; )</h3>
<p>This method opens the model directory and execute a &quot;.pl&quot; file containing the model declaration,</p>
<p>This perl file must return an array ref to declare models. E.g.:</p>

<pre> [
  [
   name =&gt; 'Class_1',
   element =&gt; [ ... ]
  ],
  [
   name =&gt; 'Class_2',
   element =&gt; [ ... ]
  ]
 ];
</pre>
<p>do not put &quot;1;&quot; at the end or &quot;load&quot; will not work</p>
<p>When a model name contain a &quot;::&quot; (e.g &quot;Foo::Bar&quot;), &quot;load&quot; looks for a file named &quot;Foo/Bar.pl&quot;.</p>
<p>This method also searches in &quot;Foo/Bar.d&quot; directory for additional model information. Model snippet found there are loaded with augment_config_class.</p>
<p>Returns a list containing the names of the loaded classes. For instance, if &quot;Foo/Bar.pl&quot; contains a model for &quot;Foo::Bar&quot; and &quot;Foo::Bar2&quot;, &quot;load&quot; returns &quot;( 'Foo::Bar' , 'Foo::Bar2' )&quot;.</p> <h3>augment_config_class (name =&gt; '...', class_data )</h3>
<p>Enhance the feature of a configuration class. This method uses the same parameters as &quot;create_config_class&quot;. See &quot;Model Plugin&quot; in Config::Model::Manual::ModelCreationAdvanced for more details on creating model plugins.</p> <h2>Model query</h2> <h3>model</h3>
<p>Returns a hash containing the model declaration of the passed model name. Do not modify the content of the returned data structure.</p>

<pre> my $cloned = $model-&gt;model('Foo');
</pre> <h3>get_model_clone</h3>
<p>Like &quot;model&quot;, returns a hash containing the model declaration of the passed model name, this time in a deep clone of the data structure.</p>

<pre> my $cloned = $model-&gt;get_model_clone('Foo');
</pre> <h3>generate_doc ( top_class_name , directory , [ \%done ] )</h3>
<p>Generate POD document for configuration class top_class_name and all classes used by top_class_name, and write them in specified directory.</p>
<p>&quot;\%done&quot; is an optional reference to a hash used to avoid writing twice the same documentation when this method is called several times.</p> <h3>get_element_model( config_class_name , element)</h3>
<p>Return a hash containing the model declaration for the specified class and element.</p> <h3>get_element_name( class =&gt; Foo )</h3>
<p>Get all names of the elements of class &quot;Foo&quot;.</p> <h3>get_element_property</h3>
<p>Returns the property of an element from the model.</p>
<p>Parameters are:</p>
<dl> 
<dt>class</dt> 
 
<dt>element</dt> 
 
<dt>property</dt> 

</dl> <h3>list_class_element</h3>
<p>Returns a string listing all the class and elements. Useful for debugging your configuration model.</p> <h2>Error handling</h2>
<p>Errors are handled with an exception mechanism.</p>
<p>When a strongly typed Value object gets an authorized value, it raises an exception. If this exception is not caught, the programs exits.</p>
<p>See Config::Model::Exception for details on the various exception classes provided with &quot;Config::Model&quot;.</p> <h2>Logging</h2>
<p>See &quot;Logging&quot; in cme</p> <h3>initialize_log4perl</h3>
<p>This method can be called to load Log::Log4perl configuration from &quot;~/.log4config-model&quot;, or from &quot;/etc/log4config-model.conf&quot; files or from default configuration &lt;https://github.com/dod38fr/config-model/blob/master/lib/Config/Model/log4perl.conf&gt;.</p>
<p>Accepts &quot;verbose&quot; parameter with a list of log classes that are added to the log4perl configuration read above.</p>
<p>For instance, with &quot;verbose =&gt; 'Loader'&quot;, log4perl is initialised with</p>

<pre> log4perl.logger.Verbose.Loader = INFO, PlainMsgOnScreen
</pre>
<p>Likewise, with &quot;verbose =&gt; [ 'Loader', 'Foo' ]&quot;, log4perl is initialised with:</p>

<pre> log4perl.logger.Verbose.Loader = INFO, PlainMsgOnScreen
 log4perl.logger.Verbose.Foo    = INFO, PlainMsgOnScreen
</pre>
<p>Currently, this module supports only &quot;Loader&quot; as verbose parameters.</p> <h2>BUGS</h2>
<p>Given Murphy's law, the author is fairly confident that you will find bugs or miss some features. Please report them to https://github.com/dod38fr/config-model/issues The author will be notified, and then you'll automatically be notified of progress on your bug.</p> <h2>FEEDBACK</h2>
<p>Feedback from users are highly desired. If you find this module useful, please share your use cases, success stories with the author or with the config-model- users mailing list.</p> <h2>PROJECT FOUNDER</h2>
<p>Dominique Dumont, &quot;ddumont@cpan.org&quot;</p> <h2>CREDITS</h2>
<p>Contributors to this project are listed in alphabetical order:</p>

<pre>  Harley Pig
  Ilya Arosov
  Jose Luis Perez Diez
  Krzysztof Tyszecki
  Mathieu Arnold
  Mohammad S Anwar
  Topi Miettinen
</pre>
<p>Many thanks for your help</p> <h2>SEE ALSO</h2>
<p>Config::Model::Instance,</p>
<p>&lt;https://github.com/dod38fr/config-model/wiki&gt;</p>
<p>&lt;https://github.com/dod38fr/config-model/wiki/Creating-models&gt;</p> <h3>Model elements</h3>
<p>The arrow shows inheritance between classes</p>
<ul> <li>Config::Model::Node &lt;- Config::Model::AnyThing</li> <li>Config::Model::HashId &lt;- Config::Model::AnyId &lt;- Config::Model::AnyThing</li> <li>Config::Model::ListId &lt;- Config::Model::AnyId &lt;- Config::Model::AnyThing</li> <li>Config::Model::Value &lt;- Config::Model::AnyThing</li> <li>Config::Model::CheckList &lt;- Config::Model::AnyThing</li> <li>Config::Model::WarpedNode &lt;- Config::Model::AnyThing</li>
</ul> <h3>command line</h3>
<p>cme.</p> <h3>Read and write backends</h3>
<ul> <li>Config::Model::Backend::Fstab &lt;- Config::Model::Backend::Any</li> <li>Config::Model::Backend::IniFile &lt;- Config::Model::Backend::Any</li> <li>Config::Model::Backend::PlainFile &lt;- Config::Model::Backend::Any</li> <li>Config::Model::Backend::ShellVar &lt;- Config::Model::Backend::Any</li>
</ul> <h3>Model utilities</h3>
<ul> <li>Config::Model::Annotation</li> <li>Config::Model::BackendMgr: Used by &quot;Config::Model::Node&quot; object</li> <li>Config::Model::Describe</li> <li>Config::Model::Dumper</li> <li>Config::Model::DumpAsData</li> <li>Config::Model::IdElementReference</li> <li>Config::Model::Iterator</li> <li>Config::Model::Loader</li> <li>Config::Model::ObjTreeScanner</li> <li>Config::Model::Report</li> <li>Config::Model::Searcher: Search element in configuration model.</li> <li>Config::Model::SimpleUI</li> <li>Config::Model::TreeSearcher: Search string or regexp in configuration tree.</li> <li>Config::Model::TermUI</li> <li>Config::Model::Iterator</li> <li>Config::Model::ValueComputer</li> <li>Config::Model::Warper</li>
</ul> <h3>Test framework</h3>
<dl> 
<dt>•</dt> 
<dd>Config::Model::Tester</dd>
</dl> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/Config-Model&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/C/Config-Model&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=Config-Model&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=Config::Model&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;ddumont at cpan.org&quot;, or through the web interface at &lt;https://github.com/dod38fr/config-model/issues&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;http://github.com/dod38fr/config-model&gt;</p>

<pre>  git clone git://github.com/dod38fr/config-model.git
</pre>

---
title: "Class::MakeMethods::Template(3)"
name: "class-makemethods-template"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-template/"
description: "Class::MakeMethods::Template – Extensible code templates"
---

<p>Class::MakeMethods::Template – Extensible code templates</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Template::Hash (
    'new'       =&gt; 'new',
    'string'    =&gt; 'foo',
    'number'    =&gt; 'bar',
  );
   
  my $obj = MyObject-&gt;new( foo =&gt; "Foozle", bar =&gt; 23 );
  print $obj-&gt;foo();
  $obj-&gt;bar(42);</code></pre><h2>MOTIVATION</h2>
<p>If you compare the source code of some of the closure-generating methods provided by other subclasses of Class::MakeMethods, such as the &quot;hash&quot; accessors provided by the various Standard::* subclasses, you will notice a fair amount of duplication. This module provides a way of assembling common pieces of code to facilitate support the maintenance of much larger libraries of generated methods.</p> <h2>DESCRIPTION</h2>
<p>This module extends the Class::MakeMethods framework by providing an abstract superclass for extensible code-templating method generators.</p>
<p>Common types of methods are generalized into <b>template definitions</b>. For example, &quot;Template::Generic&quot;'s &quot;new&quot; provides a template for methods that create object instances, while &quot;Template::Generic&quot;'s &quot;scalar&quot; is a template for methods that allow you to get and set individual scalar values.</p>
<p>Thse definitions are then re-used and modified by various <b>template</b> <b>subclasses</b>. For example, the &quot;Template::Hash&quot; subclass supports blessed-hash objects, while the &quot;Template::Global&quot; subclass supports shared data; each of them includes an appropriate version of the &quot;scalar&quot; accessor template for those object types.</p>
<p>Each template defines one or more <b>behaviors</b>, individual methods which can be installed in a calling package, and <b>interfaces</b>, which select from those behaviours and indicate the names to install the methods under.</p>
<p>Each individual meta-method defined by a calling package requires a <b>method name</b>, and may optionally include other key-value <b>parameters</b>, which can control the operation of some meta-methods.</p> <h2>USAGE</h2> <h3>Class::MakeMethods Calling Conventions</h3>
<p>When you &quot;use&quot; this package, the method declarations you provide as arguments cause subroutines to be generated and installed in your module.</p>
<p>You can also omit the arguments to &quot;use&quot; and instead make methods at runtime by passing the declarations to a subsequent call to &quot;make()&quot;.</p>
<p>You may include any number of declarations in each call to &quot;use&quot; or &quot;make()&quot;. If methods with the same name already exist, earlier calls to &quot;use&quot; or &quot;make()&quot; win over later ones, but within each call, later declarations superceed earlier ones.</p>
<p>You can install methods in a different package by passing &quot;-TargetClass =&gt; <i>package</i>&quot; as your first arguments to &quot;use&quot; or &quot;make&quot;.</p>
<p>See Class::MakeMethods for more details.</p> <h3>Passing Parameters</h3>
<p>The following types of Basic declarations are supported:</p>
<ul> <li><i>generator_type</i> =&gt; &quot;<i>method_name</i>&quot;</li> <li><i>generator_type</i> =&gt; &quot;<i>name_1</i> <i>name_2</i>...&quot;</li> <li><i>generator_type</i> =&gt; [ &quot;<i>name_1</i>&quot;, &quot;<i>name_2</i>&quot;, ...]</li>
</ul>
<p>See &quot;TEMPLATE CLASSES&quot; in Class::MakeMethods::Docs::Catalog for a list of the supported values of <i>generator_type</i>.</p>
<p>For each method name you provide, a subroutine of the indicated type will be generated and installed under that name in your module.</p>
<p>Method names should start with a letter, followed by zero or more letters, numbers, or underscores.</p> <h3>Standard Declaration Syntax</h3>
<p>The Standard syntax provides several ways to optionally associate a hash of additional parameters with a given method name.</p>
<ul> <li><i>generator_type</i> =&gt; [ &quot;<i>name_1</i>&quot; =&gt; { <i>param</i>=&gt;<i>value</i>... }, ... ] <p>A hash of parameters to use just for this method name.</p> <p>(Note: to prevent confusion with self-contained definition hashes, described below, parameter hashes following a method name must not contain the key 'name'.)</p> </li> <li><i>generator_type</i> =&gt; [ [ &quot;<i>name_1</i>&quot;, &quot;<i>name_2</i>&quot;, ... ] =&gt; { <i>param</i>=&gt;<i>value</i>... } ] <p>Each of these method names gets a copy of the same set of parameters.</p> </li> <li><i>generator_type</i> =&gt; [ { &quot;name&quot;=&gt;&quot;<i>name_1</i>&quot;, <i>param</i>=&gt;<i>value</i>... }, ... ] <p>By including the reserved parameter &quot;name&quot;, you create a self contained declaration with that name and any associated hash values.</p> </li>
</ul>
<p>Basic declarations, as described above, are treated as having an empty parameter hash.</p> <h3>Default Parameters</h3>
<p>A set of default parameters to be used for several declarations may be specified using any of the following types of arguments to a Template method generator call:</p>
<ul> <li>'-<i>param</i>' =&gt; '<i>value</i>' <p>Set a default value for the specified parameter.</p> </li> <li>'--' =&gt; { '<i>param</i>' =&gt; '<i>value</i>', ... } <p>Set default values for one or more parameters. Equivalent to a series of '-<i>param</i>' =&gt; '<i>value</i>' pairs for each pair in the referenced hash.</p> </li> <li>'--<i>special_param_value</i>' <p>Specifies a value for special parameter; the two supported parameter types are:</p> </li>
</ul> <ul> <li>'--<i>interface_name</i>' <p>Select a predefined interface; equivalent to '-interface'=&gt; '<i>interface_name</i>'.</p> <p>For more information about interfaces, see &quot;Selecting Interfaces&quot; below.</p> </li> <li>'--<i>modifier_name</i>' <p>Select a global behavior modifier, such as '--private' or '--protected'.</p> <p>For more information about modifiers, see &quot;Selecting Modifiers&quot; below.</p> </li>
</ul> 
<p>Parameters set in these ways are passed to each declaration that follows it until the end of the method-generator argument array, or until overridden by another declaration. Parameters specified in a hash for a specific method name, as discussed above, will override the defaults of the same name for that particular method.</p> <h2>PARAMETER REFERENCE</h2>
<p>Each meta-method is allocated a hash in which to store its parameters and optional information.</p>
<p>(Note that you can not override parameters on a per-object level.)</p> <h3>Special Parameters</h3>
<p>The following parameters are pre-defined or have a special meaning:</p>
<ul> <li>name <p>The primary name of the meta-method. Note that the subroutines installed into the calling package may be given different names, depending on the rules specified by the interface.</p> </li> <li>interface <p>The name of a predefined interface, or a reference to a custom interface, to use for this meta-method. See &quot;Selecting Interfaces&quot;, below.</p> </li> <li>modifier <p>The names of one or more predefined modifier flags. See &quot;Selecting Modifiers&quot;, below.</p> </li>
</ul> <h3>Informative Parameters</h3>
<p>The following parameters are set automatically when your meta-method is declared:</p>
<ul> <li>target_class <p>The class that requested the meta-method, into which its subroutines will be installed.</p> </li> <li>template_name <p>The Class::MakeMethods::Template method used for this declaration.</p> </li> <li>template_class <p>The Class::MakeMethods::Template subclass used for this declaration.</p> </li>
</ul> <h3>Other Parameters</h3>
<p>Specific subclasses and template types provide support for additional parameters.</p>
<p>Note that you generally should not arbitrarily assign additional parameters to a meta-method unless you know that they do not conflict with any parameters already defined or used by that meta-method.</p> <h3>Parameter Expansion</h3>
<p>If a parameter specification contains '*', it is replaced with the primary method name.</p>
<p>Example: The following defines counter (*, *_incr, *_reset) meta-methods j and k, which use the hash keys j_index and k_index to fetch and store their values.</p>

<pre>  use Class::MakeMethods::Template::Hash
    counter =&gt; [ '-hash_key' =&gt; '*_index', qw/ j k / ];
</pre>
<p>(See Class::MakeMethods::Template::Hash for information about the &quot;hash_key&quot; parameter.)</p>
<p>If a parameter specification contains '*{<i>param</i>}', it is replaced with the value of that parameter.</p>
<p>Example: The following defines a Hash scalar meta-method which will store its value in a hash key composed of the defining package's name and individual method name, such as &quot;$self-&gt;{<i>MyObject</i>-<i>foo</i>}&quot;:</p>

<pre>  use Class::MakeMethods::Template::Hash
    'scalar' =&gt; [ '-hash_key' =&gt; '*{target_class}-*{name}', qw/ l / ];
</pre> <h3>Selecting Interfaces</h3>
<p>Each template provides one or more predefined interfaces, each of which specifies one or more methods to be installed in your package, and the method names to use. Check the documentation for specific templates for a list of which interfaces they define.</p>
<p>An interface may be specified for a single method by providing an 'interface' parameter:</p>
<ul> <li>'<i>interface_name</i>' <p>Select a predefined interface.</p> <p>Example: Instead of the normal Hash scalar method named x, the following creates methods with &quot;Java-style&quot; names and behaviors, getx and setx.</p>  <pre>  use Class::MakeMethods::Template::Hash
    'scalar' =&gt; [ 'x' =&gt; { interface=&gt;'java' } ];
    </pre> <p>(See &quot;scalar&quot; in Class::MakeMethods::Template::Generic for a description of the &quot;java&quot; interface.)</p> </li> <li>'<i>behavior_name</i>' <p>A simple interface consisting only of the named behavior.</p> <p>For example, the below declaration creates a read-only methods named q. (There are no set or clear methods, so any value would have to be placed in the hash by other means.)</p>  <pre>  use Class::MakeMethods::Template::Hash (
    'scalar' =&gt; [ 'q' =&gt; { interface=&gt;'get' } ] 
  );
    </pre> </li> <li>{ '<i>subroutine_name_pattern</i>' =&gt; '<i>behavior_name</i>', ... } <p>A custom interface consists of a hash-ref that maps subroutine names to the associated behaviors. Any &quot;*&quot; characters in <i>subroutine_name_pattern</i> are replaced with the declared method name.</p> <p>For example, the below delcaration creates paired get_w and set_w methods:</p>  <pre>  use Class::MakeMethods::Template::Hash (
    'scalar' =&gt; [ 'w' =&gt; { interface=&gt; { 'get_*'=&gt;'get', 'set_*'=&gt;'set' } } ] 
  );
    </pre> </li>
</ul>
<p>Some interfaces provide very different behaviors than the default interface.</p>
<p>Example: The following defines a method g, which if called with an argument appends to, rather than overwriting, the current value:</p>

<pre>  use Class::MakeMethods::Template::Hash
    'string' =&gt; [ '--get_concat', 'g' ];
</pre>
<p>A named interface may also be specified as a default in the argument list with a leading '--' followed by the interface's name.</p>
<p>Example: Instead of the normal Hash scalar methods (named x and clear_x), the following creates methods with &quot;Java-style&quot; names and behaviors (getx, setx).</p>

<pre>  use Class::MakeMethods::Template::Hash
    'scalar' =&gt; [ '--java', 'x'  ];
</pre>
<p>An interface set in this way affects all meta-methods that follow it until another interface is selected or the end of the array is reached; to return to the original names request the 'default' interface.</p>
<p>Example: The below creates &quot;Java-style&quot; methods for e and f, &quot;normal scalar&quot; methods for g, and &quot;Eiffel-style&quot; methods for h.</p>

<pre>  use Class::MakeMethods::Template::Hash
    'scalar' =&gt; [
      '--java'=&gt; 'e', 'f', 
      '--default'=&gt; 'g', 
      '--eiffel'=&gt; 'h',
    ];
</pre> <h3>Selecting Modifiers</h3>
<p>You may select modifiers, which will affect all behaviors.</p>

<pre>  use Class::MakeMethods::Template::Hash
      'scalar' =&gt; [ 'a', '--protected' =&gt; 'b', --private' =&gt; 'c' ];
</pre>
<p>Method b croaks if it's called from outside of the current package or its subclasses.</p>
<p>Method c croaks if it's called from outside of the current package.</p>
<p>See the documentation for each template to learn which modifiers it supports.</p> <h3>Runtime Parameter Access</h3>
<p>If the meta-method is defined using an interface which includes the attributes method, run-time access to meta-method parameters is available.</p>
<p>Example: The following defines a counter meta-method named y, and then later changes the 'join' parameter for that method at runtime.</p>

<pre>  use Class::MakeMethods ( get_concat =&gt; 'y' );
  
  y_attributes(undef, 'join', &quot;\t&quot; )
  print y_attributes(undef, 'join')
</pre> <h2>EXTENDING</h2>
<p>You can create your own method-generator templates by following the below outline.</p> <h3>Mechanisms</h3>
<p>Dynamic generation of methods in Perl generally depends on one of two approaches: string evals, which can be as flexible as your string-manipulation functions allow, but are run-time resource intensive; or closures, which are limited by the number of subroutine constructors you write ahead of time but which are faster and smaller than evals.</p>
<p>Class::MakeMethods::Template uses both of these approaches: To generate different types of subroutines, a simple text-substitution mechanism combines bits of Perl to produce the source code for a subroutine, and then evals those to produce code refs. Any differences which can be handled with only data changes are managed at the closure layer; once the subroutines are built, they are repeatedly bound as closures to hashes of parameter data.</p> <h3>Code Generation</h3>
<p>A substitution-based &quot;macro language&quot; is used to assemble code strings. This happens only once per specific subclass/template/behavior combination used in your program. (If you have disk-caching enabled, the template interpretation is only done once, and then saved; see below.)</p>
<p>There are numerous examples of this within the Generic interface and its subclasses; for examples, look at the following methods: Universal:generic, Generic:scalar, Hash:generic, and Hash:scalar.</p>
<p>See Class::MakeMethods::Utility::TextBuilder for more information.</p> <h3>Template Definitions</h3>
<p>Template method generators are declared by creating a subroutine that returns a hash-ref of information about the template. When these subroutines are first called, the template information is filled in with imported and derived values, blessed as a Class::MakeMethods::Template object, and cached.</p>
<p>Each &quot;use&quot; of your subclass, or call to its &quot;make&quot;, causes these objects to assemble the requested methods and return them to Class::MakeMethods for installation in the calling package.</p>
<p>Method generators defined this way will have support for parameters, custom interfaces, and the other features discussed above.</p>
<p>(Your module may also use the &quot;Aliasing&quot; and &quot;Rewriting&quot; functionality described in &quot;EXTENDING&quot; in Class::MakeMethods.)</p>
<p>Definition hashes contain several types of named resources in a second level of hash-refs under the following keys:</p>
<ul> <li>interface - Naming styles (see &quot;Defining Interfaces&quot;, below)</li> <li>params - Default parameters for meta-methods declared with this template (see &quot;Default Parameters&quot;, below)</li> <li>behavior - Method recipes (see &quot;Defining Behaviors&quot;, below)</li> <li>code_expr - Bits of code used by the behaviors</li>
</ul> <h3>Minimum Template Definition</h3>
<p>You must at least specify one behavior; all other information is optional.</p>
<p>Class::MakeMethods will automatically fill in the template name and class as 'template_name' and 'template_class' entries in the version of your template definition hash that it caches and uses for future execution.</p>
<p>For example a simple sub-class that defines a method type upper_case_get_set might look like this:</p>

<pre>  package Class::MakeMethods::UpperCase;
  use Class::MakeMethods '-isasubclass';
  
  sub uc_scalar {
    return { 
      'behavior' =&gt; {
        'default' =&gt; sub { 
          my $m_info = $_[0]; 
          return sub {
            my $self = shift;
            if ( scalar @_ ) { 
              $self-&gt;{ $m_info-&gt;{'name'} } = uc( shift ) 
            } else {
              $self-&gt;{ $m_info-&gt;{'name'} };
            }
          }
        },
      }
    }
  }
</pre>
<p>And a caller could then use it to generate methods in their package by invoking:</p>

<pre>  Class::MakeMethods::UpperCase-&gt;make( 'uc_scalar' =&gt; [ 'foo' ] );
</pre> <h3>Default Parameters</h3>
<p>Each template may include a set of default parameters for all declarations as &quot;params =&gt; <i>hash_ref</i>&quot;.</p>
<p>Template-default parameters can be overridden by interface '-params', described below, and and method-specific parameters, described above.</p> <h3>Defining Interfaces</h3>
<p>Template definitions may have one or more interfaces, including the default one, named 'default', which is automatically selected if another interface is not requested. (If no default interface is provided, one is constructed, which simply calls for a behavior named default.)</p>
<p>Most commonly, an interface is specified as a hash which maps one or more subroutine names to the behavior to use for each. The interface subroutine names generally contain an asterisk character, '*', which will be replaced by the name of each meta-method.</p>
<p>Example: The below defines methods e_get, e_set, and e_clear.</p>

<pre>  use Class::MakeMethods::Template::Hash
    'scalar' =&gt; [
      -interface=&gt;{ '*_clear'=&gt;clear, '*_get'=&gt;'get', '*_set'=&gt;'set' }, 'e' 
    ];
</pre>
<p>If the provided name does not contain an asterisk, it will not be modified for individual meta-methods; for examples, see the bit_fields method generated by Generic bits, and the DESTROY method generated by InsideOut meta-methods.</p>
<p>In addition to the name-to-behavior correspondences described above, interfaces may also contain additional entries with keys beginning with the '-' character which are interpreted as follows:</p>
<ul> <li>&quot;-params =&gt; <i>hash_ref</i>&quot; <p>Interfaces may include a '-params' key and associated reference to a hash of default parameters for that interface.</p> </li> <li>&quot;-base =&gt; <i>interface_name</i>&quot; <p>Interfaces can be based on previously existing ones by including a -base specification in the the hash. The base value should contain one or more space-separated names of the interfaces to be included.</p> <p>Example: The below defines methods getG, setG, and clearG.</p>  <pre>  use Class::MakeMethods::Template::Hash
    'scalar' =&gt; [
      -interface =&gt; { -base=&gt;'java', 'clear*'=&gt;'clear' }, qw/ G / 
    ];
    </pre> <p>If multiple interfaces are included in the -base specification and specify different behaviors for the same subroutine name, the later ones will override the earlier. Names which appear in the base interface can be overridden by providing a new value, or a name can be removed by mapping it to undef or the empty string.</p> <p>Example: The following defines a get-set meta-method h, but suppresses the clear_h method:</p>  <pre>  use Class::MakeMethods::Template::Hash
    'scalar' =&gt; [
      -interface =&gt; { -base=&gt;'with_clear', 'clear_*'=&gt;'' }, qw/ h / 
    ];
    </pre> </li>
</ul> <h3>Defining Behaviors</h3>
<p>Behaviors can be provided as text which is eval'd to form a closure-generating subroutine when it's first used; $self is automatically defined and assigned the value of the first argument.</p>

<pre>      'behavior' =&gt; {
        'default' =&gt; q{
            if ( scalar @_ ) { $self-&gt;{ $m_info-&gt;{'name'} } = uc shift }
            $self-&gt;{ $m_info-&gt;{'name'} };
        },
      }
</pre>
<p>A simple substitution syntax provides for macro interpretation with definition strings. This functionality is currently undocumented; for additional details see the _interpret_text_builder function in Class::MakeMethods, and review the code_expr hashes defined in Class::MakeMethods::Generic.</p> <h3>Importing</h3>
<p>You can copy values out of other template definitions by specifying an '-import' key and corresponding hash reference. You can specify an -import for inside any of the template definition sub-hashes. If no -import is specified for a subhash, and there is a top-level -import value, it is used instead.</p>
<p>Inside an -import hash, provide &quot;<i>TemplateClass</i>:<i>type</i>&quot; names for each source you wish to copy from, and the values to import, which can be a string, a reference to an array of strings, or '*' to import everything available. (The order of copying is not defined.)</p>
<p>Example: The below definition creates a new template which is identical to an existing one.</p>

<pre>  package Class::MakeMethods::MyMethods;
  sub scalarama {
    { -import =&gt; { 'Template::Hash:scalar' =&gt; '*' } }
  }
</pre>
<p>Values that are already set are not modified, unless they're an array ref, in which case they're added to.</p>
<p>Example:</p>

<pre>  package Class::MakeMethods::MyMethods;
  sub foo_method {
    { 'behavior' =&gt; {
      '-init' =&gt; [ sub {  warn &quot;Defining foo_method $_[0]-&gt;{'name'}&quot; } ],
      'default' =&gt; q{ warn &quot;Calling foo_method behavior&quot; }.
    } }
  }
  sub bar_method {
    { 'behavior' =&gt; {
      -import =&gt; { 'MyMethods:foo_method' =&gt; '*' },
      '-init' =&gt; [ sub {  warn &quot;Defining bar_method $_[0]-&gt;{'name'}&quot; } ],
      'default' =&gt; q{ warn &quot;Calling bar_method behavior&quot; }.
    } }
  }
</pre>
<p>In this case, the bar_method ends up with an array of two '-init' subroutines, its own and the imported one, but only its own default behavior.</p> <h3>Modifying Existing Templates</h3>
<p>You can over-write information contained in template definitions to alter their subsequent behavior.</p>
<p>Example: The following extends the Hash:scalar template definition by adding a new interface, and then uses it to create scalar accessor methods named access_p and access_q that get and set values for the hash keys 'p' and 'q':</p>

<pre>  Class::MakeMethods::Template::Hash-&gt;named_method('scalar')-&gt;
          {'interface'}{'frozzle'} = { 'access_*'=&gt;'get_set' };
  package My::Object;
  Class::MakeMethods::Template::Hash-&gt;make( 'scalar' =&gt; [ --frozzle =&gt; qw( p q ) ] );
  $object-&gt;access_p('Potato');    # $object-&gt;{p} = 'Potato'
  print $object-&gt;access_q();      # print $object-&gt;{q}
</pre>
<p>Note that this constitutes &quot;action at a distance&quot; and will affect subsequent use by other packages; unless you are &quot;fixing&quot; the current behavior, you are urged to create your own template definition which imports the base behavior of the existing template and overrides the information in question.</p>
<p>Example: The following safely declares a new version of Hash:scalar with the desired additional interface:</p>

<pre>  package My::Methods;
  
  sub scalar {
    { 
      -import =&gt; { 'Template::Hash:scalar' =&gt; '*' } ,
      interface =&gt; { 'frozzle' =&gt; { 'access_*'=&gt;'get_set' } },
    }
  }
  package My::Object;
  My::Methods-&gt;make( 'scalar' =&gt; [ --frozzle =&gt; qw( p q ) ] );
</pre> <h3>Disk Caching</h3>
<p>To enable disk caching of generated code, create an empty directory and pass it to the DiskCache package:</p>

<pre>  use Class::MakeMethods::Utility::DiskCache qw( /my/code/dir );
</pre>
<p>This has a mixed effect on performance, but has the notable advantage of letting you view the subroutines that are being generated by your templates.</p>
<p>See Class::MakeMethods::Utility::DiskCache for more information.</p> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Examples for some illustrations of what you can do with this package.</p>
<p>For distribution, installation, support, copyright and license information, see Class::MakeMethods::Docs::ReadMe.</p>

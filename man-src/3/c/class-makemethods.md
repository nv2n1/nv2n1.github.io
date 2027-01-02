---
title: "Class::MakeMethods(3)"
name: "class-makemethods"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods/"
description: "Class::MakeMethods – Generate common types of methods"
---

<p>Class::MakeMethods – Generate common types of methods</p> <h2>SYNOPSIS</h2>
<pre><code>  # Generates methods for your object when you "use" it.
  package MyObject;
  use Class::MakeMethods::Standard::Hash (
    'new'       =&gt; 'new',
    'scalar'    =&gt; 'foo',
    'scalar'    =&gt; 'bar',
  );
  
  # The generated methods can be called just like normal ones
  my $obj = MyObject-&gt;new( foo =&gt; "Foozle", bar =&gt; "Bozzle" );
  print $obj-&gt;foo();
  $obj-&gt;bar("Barbados");</code></pre><h2>DESCRIPTION</h2>
<p>The Class::MakeMethods framework allows Perl class developers to quickly define common types of methods. When a module &quot;use&quot;s Class::MakeMethods or one of its subclasses, it can select from a variety of supported method types, and specify a name for each method desired. The methods are dynamically generated and installed in the calling package.</p>
<p>Construction of the individual methods is handled by subclasses. This delegation approach allows for a wide variety of method-generation techniques to be supported, each by a different subclass. Subclasses can also be added to provide support for new types of methods.</p>
<p>Over a dozen subclasses are available, including implementations of a variety of different method-generation techniques. Each subclass generates several types of methods, with some supporting their own open-eneded extension syntax, for hundreds of possible combinations of method types.</p> <h2>GETTING STARTED</h2> <h3>Motivation</h3>
<pre>  &quot;Make easy things easier.&quot;
</pre>
<p>This module addresses a problem encountered in object-oriented development wherein numerous methods are defined which differ only slightly from each other.</p>
<p>A common example is accessor methods for hash-based object attributes, which allow you to get and set the value $self-&gt;{'foo'} by calling a method $self-&gt;<b>foo()</b>.</p>
<p>These methods are generally quite simple, requiring only a couple of lines of Perl, but in sufficient bulk, they can cut down on the maintainability of large classes.</p>
<p>Class::MakeMethods allows you to simply declare those methods to be of a predefined type, and it generates and installs the necessary methods in your package at compile-time.</p> <h3>A Contrived Example</h3>
<p>Object-oriented Perl code is widespread -- you've probably seen code like the below a million times:</p>

<pre>  my $obj = MyStruct-&gt;new( foo=&gt;&quot;Foozle&quot;, bar=&gt;&quot;Bozzle&quot; );
  if ( $obj-&gt;foo() =~ /foo/i ) {
    $obj-&gt;bar(&quot;Barbados!&quot;);
  }
  print $obj-&gt;summary();
</pre>
<p>(If this doesn't look familiar, take a moment to read perlboot and you'll soon learn more than's good for you.)</p>
<p>Typically, this involves creating numerous subroutines that follow a handful of common patterns, like constructor methods and accessor methods. The classic example is accessor methods for hash-based object attributes, which allow you to get and set the value <i>self</i>-&gt;{<i>foo</i>} by calling a method <i>self</i>-&gt;<i>foo</i>(). These methods are generally quite simple, requiring only a couple of lines of Perl, but in sufficient bulk, they can cut down on the maintainability of large classes.</p>
<p>Here's a possible implementation for the class whose interface is shown above:</p>

<pre>  package MyStruct;
  
  sub new {
    my $callee = shift;
    my $self = bless { @_ }, (ref $callee || $callee);
    return $self;
  }
  sub foo {
    my $self = shift;
    if ( scalar @_ ) {
      $self-&gt;{'foo'} = shift();
    } else {
      $self-&gt;{'foo'}
    }
  }
  sub bar {
    my $self = shift;
    if ( scalar @_ ) {
      $self-&gt;{'bar'} = shift();
    } else {
      $self-&gt;{'bar'}
    }
  }
  sub summary {
    my $self = shift;
    join(', ', map { &quot;\u$_: &quot; . $self-&gt;$_() } qw( foo bar ) )
  }
</pre>
<p>Note in particular that the foo and bar methods are almost identical, and that the new method could be used for almost any class; this is precisely the type of redundancy Class::MakeMethods addresses.</p>
<p>Class::MakeMethods allows you to simply declare those methods to be of a predefined type, and it generates and installs the necessary methods in your package at compile-time.</p>
<p>Here's the equivalent declaration for that same basic class:</p>

<pre>  package MyStruct;
  use Class::MakeMethods::Standard::Hash (
    'new'       =&gt; 'new',
    'scalar'    =&gt; 'foo',
    'scalar'    =&gt; 'bar',
  );
  
  sub summary {
    my $self = shift;
    join(', ', map { &quot;\u$_: &quot; . $self-&gt;$_() } qw( foo bar ) )
  }
</pre>
<p>This is the basic purpose of Class::MakeMethods: The &quot;boring&quot; pieces of code have been replaced by succinct declarations, placing the focus on the &quot;unique&quot; or &quot;custom&quot; pieces.</p> <h3>Finding the Method Types You Need</h3>
<p>Once you've grasped the basic idea -- simplifying repetitive code by generating and installing methods on demand -- the remaining complexity basically boils down to figuring out which arguments to pass to generate the specific methods you want.</p>
<p>Unfortunately, this is not a trivial task, as there are dozens of different types of methods that can be generated, each with a variety of options, and several alternative ways to write each method declaration. You may prefer to start by just finding a few examples that you can modify to accomplish your immediate needs, and defer investigating all of the extras until you're ready to take a closer look.</p> <h3>Other Documentation</h3>
<p>The remainder of this document focuses on points of usage that are common across all subclasses, and describes how to create your own subclasses.</p>
<p>If this is your first exposure to Class::MakeMethods, you may want to skim over the rest of this document, then take a look at the examples and one or two of the method-generating subclasses to get a more concrete sense of typical usage, before returning to the details presented below.</p>
<ul> <li>A collection of sample uses is available in Class::MakeMethods::Docs::Examples.</li> <li>Some of the most common object and class methods are available from Class::MakeMethods::Standard::Hash, Class::MakeMethods::Standard::Global and Class::MakeMethods::Standard::Universal.</li> <li>If you need a bit more flexibility, see Class::MakeMethods::Composite for method generators which offer more customization options, including pre- and post-method callback hooks.</li> <li>For the largest collection of methods and options, see Class::MakeMethods::Template, which uses a system of dynamic code generation to allow endless variation.</li> <li>A listing of available method types from each of the different subclasses is provided in Class::MakeMethods::Docs::Catalog.</li>
</ul> <h2>CLASS ARCHITECTURE</h2>
<p>Because there are so many common types of methods one might wish to generate, the Class::MakeMethods framework provides an extensible system based on subclasses.</p>
<p>When your code requests a method, the MakeMethods base class performs some standard argument parsing, delegates the construction of the actual method to the appropriate subclass, and then installs whatever method the subclass returns.</p> <h3>The MakeMethods Base Class</h3>
<p>The Class::MakeMethods package defines a superclass for method-generating modules, and provides a calling convention, on-the-fly subclass loading, and subroutine installation that will be shared by all subclasses.</p>
<p>The superclass also lets you generate several different types of methods in a single call, and will automatically load named subclasses the first time they're used.</p> <h3>The Method Generator Subclasses</h3>
<p>The type of method that gets created is controlled by the specific subclass and generator function you request. For example, &quot;Class::MakeMethods::Standard::Hash&quot; has a generator function &quot;scalar()&quot;, which is responsible for generating simple scalar-accessor methods for blessed-hash objects.</p>
<p>Each generator function specified is passed the arguments specifying the method the caller wants, and produces a closure or eval-able sequence of Perl statements representing the ready-to-install function.</p> <h3>Included Subclasses</h3>
<p>Because each subclass defines its own set of method types and customization options, a key step is to find your way to the appropriate subclasses.</p>
<dl> 
<dt>Standard (See Class::MakeMethods::Standard.)</dt> 
<dd>Generally you will want to begin with the Standard::Hash subclass, to create constructor and accessor methods for working with blessed-hash objects (or you might choose the Standard::Array subclass instead). The Standard::Global subclass provides methods for class data shared by all objects in a class. <p>Each Standard method declaration can optionally include a hash of associated parameters, which allows you to tweak some of the characteristics of the methods. Subroutines are bound as closures to a hash of each method's name and parameters. Standard::Hash and Standard::Array provide object constructor and accessors. The Standard::Global provides for static data shared by all instances and subclasses, while the data for Standard::Inheritable methods trace the inheritance tree to find values, and can be overridden for any subclass or instance.</p> </dd> 
<dt>Composite (See Class::MakeMethods::Composite.)</dt> 
<dd>For additional customization options, check out the Composite subclasses, which allow you to select from a more varied set of implementations and which allow you to adjust any specific method by adding your own code-refs to be run before or after it. <p>Subroutines are bound as closures to a hash of each method's name and optional additional data, and to one or more subroutine references which make up the composite behavior of the method. Composite::Hash and Composite::Array provide object constructor and accessors. The Composite::Global provides for static data shared by all instances and subclasses, while the data for Composite::Inheritable methods can be overridden for any subclass or instance.</p> </dd> 
<dt>Template (See Class::MakeMethods::Template.)</dt> 
<dd>The Template subclasses provide an open-ended structure for objects that assemble Perl code on the fly into cachable closure-generating subroutines; if the method you need isn't included, you can extend existing methods by re-defining just the snippet of code that's different. <p>Class::MakeMethods::Template extends MakeMethods with a text templating system that can assemble Perl code fragments into a desired subroutine. The code for generated methods is eval'd once for each type, and then repeatedly bound as closures to method-specific data for better performance.</p> <p>Templates for dozens of types of constructor, accessor, and mutator methods are included, ranging from from the mundane (constructors and value accessors for hash and array slots) to the esoteric (inheritable class data and &quot;inside-out&quot; accessors with external indexes).</p> </dd> 
<dt>Basic (See Class::MakeMethods::Basic.)</dt> 
<dd>The Basic subclasses provide stripped down method generators with no configurable options, for minimal functionality (and minimum overhead). <p>Subroutines are bound as closures to the name of each method. Basic::Hash and Basic::Array provide simple object constructors and accessors. Basic::Global provides basic global-data accessors.</p> </dd> 
<dt>Emulators (See Class::MakeMethods::Emulator.)</dt> 
<dd>In several cases, Class::MakeMethods provides functionality closely equivalent to that of an existing module, and it is simple to map the existing module's interface to that of Class::MakeMethods. <p>Emulators are included for Class::MethodMaker, Class::Accessor::Fast, Class::Data::Inheritable, Class::Singleton, and Class::Struct, each of which passes the original module's test suite, usually requiring only that the name of the module be changed.</p> </dd> 
<dt>Extending</dt> 
<dd>Class::MakeMethods can be extended by creating subclasses that define additional method-generation functions. Callers can then specify the name of your subclass and generator function in their &quot;use Call::MakeMethods ...&quot; statements and your function will be invoked to produce the required closures. See &quot;EXTENDING&quot; for more information.</dd>
</dl> <h3>Naming Convention for Generated Method Types</h3>
<p>Method generation functions in this document are often referred to using the '<i>MakerClass</i>:<i>MethodType</i>' or '<i>MakerGroup</i>::<i>MakerSubclass</i>:<i>MethodType</i>' naming conventions. As you will see, these are simply the names of Perl packages and the names of functions that are contained in those packages.</p>
<p>The included subclasses are grouped into several major groups, so the names used by the included subclasses and method types reflect three axes of variation, &quot;<i>Group</i>::<i>Subclass</i>:<i>Type</i>&quot;:</p>
<dl> 
<dt>Maker Group</dt> 
<dd>Each group shares a similar style of technical implementation and level of complexity. For example, the &quot;Standard::*&quot; packages are all simple, while the &quot;Composite::*&quot; packages all support pre- and post-conditions. <p>(For a listing of the four main groups of included subclasses, see &quot;Included Subclasses&quot;&quot; in &quot;.)</p> </dd> 
<dt>Maker Subclass</dt> 
<dd>Each subclass generates methods for a similar level of scoping or underlying object type. For example, the *::Hash packages all make methods for objects based on blessed hashes, while the *::Global packages make methods that access class-wide data that will be shared between all objects in a class.</dd> 
<dt>Method Type</dt> 
<dd>Each method type produces a similar type of constructor or accessor. For examples, the *:new methods are all constructors, while the &quot;::scalar&quot; methods are all accessors that allow you to get and set a single scalar value.</dd>
</dl>
<p>Bearing that in mind, you should be able to guess the intent of many of the method types based on their names alone; when you see &quot;Standard::Hash:scalar&quot; you can read it as &quot;a type of method to access a <i>scalar</i> value stored in a <i>hash</i>-based object, with a <i>standard</i> implementation style&quot; and know that it's going to call the <b>scalar()</b> function in the Class::MakeMethods::Standard::Hash package to generate the requested method.</p> <h2>USAGE</h2>
<p>The supported method types, and the kinds of arguments they expect, vary from subclass to subclass; see the documentation of each subclass for details.</p>
<p>However, the features described below are applicable to all subclasses.</p> <h3>Invocation</h3>
<p>Methods are dynamically generated and installed into the calling package when you &quot;use Class::MakeMethods (...)&quot; or one of its subclasses, or if you later call &quot;Class::MakeMethods-&gt;make(...)&quot;.</p>
<p>The arguments to &quot;use&quot; or &quot;make&quot; should be pairs of a generator type name and an associated array of method-name arguments to pass to the generator.</p>
<ul> <li>use Class::MakeMethods::<i>MakerClass</i> ( <br/> '<i>MethodType</i>' =&gt; [ <i>Arguments</i> ], <i>...</i> <br/> );</li> <li>Class::MakeMethods::<i>MakerClass</i>-&gt;make ( <br/> '<i>MethodType</i>' =&gt; [ <i>Arguments</i> ], <i>...</i> <br/> );</li>
</ul>
<p>You may select a specific subclass of Class::MakeMethods for a single generator-type/argument pair by prefixing the type name with a subclass name and a colon.</p>
<ul> <li>use Class::MakeMethods ( <br/> '<i>MakerClass</i>:<i>MethodType</i>' =&gt; [ <i>Arguments</i> ], <i>...</i> <br/> );</li> <li>Class::MakeMethods-&gt;make ( <br/> '<i>MakerClass</i>:<i>MethodType</i>' =&gt; [ <i>Arguments</i> ], <i>...</i> <br/> );</li>
</ul>
<p>The difference between &quot;use&quot; and &quot;make&quot; is primarily one of precedence; the &quot;use&quot; keyword acts as a BEGIN block, and is thus evaluated before &quot;make&quot; would be. (See &quot;About Precedence&quot; for additional discussion of this issue.)</p> <h3>Alternative Invocation</h3>
<p>If you want methods to be declared at run-time when a previously-unknown method is invoked, see Class::MakeMethods::Autoload.</p>
<dl> 
<dt>•</dt> 
<dd>use Class::MakeMethods::Autoload '<i>MakerClass</i>:<i>MethodType</i>';</dd>
</dl>
<p>If you are using Perl version 5.6 or later, see Class::MakeMethods::Attribute for an additional declaration syntax for generated methods.</p>
<dl> 
<dt>•</dt> 
<dd>use Class::MakeMethods::Attribute '<i>MakerClass</i>'; <p>sub <i>name</i> :MakeMethod('<i>MethodType</i>' =&gt; <i>Arguments</i>);</p> </dd>
</dl> <h3>About Precedence</h3>
<p>Rather than passing the method declaration arguments when you &quot;use&quot; one of these packages, you may instead pass them to a subsequent call to the class method &quot;make&quot;.</p>
<p>The difference between &quot;use&quot; and &quot;make&quot; is primarily one of precedence; the &quot;use&quot; keyword acts as a BEGIN block, and is thus evaluated before &quot;make&quot; would be. In particular, a &quot;use&quot; at the top of a file will be executed before any subroutine declarations later in the file have been seen, whereas a &quot;make&quot; at the same point in the file will not.</p>
<p>By default, Class::MakeMethods will not install generated methods over any pre-existing methods in the target class. To override this you can pass &quot;-ForceInstall =&gt; 1&quot; as initial arguments to &quot;use&quot; or &quot;make&quot;.</p>
<p>If the same method is declared multiple times, earlier calls to &quot;use&quot; or &quot;make()&quot; win over later ones, but within each call, later declarations superceed earlier ones.</p>
<p>Here are some examples of the results of these precedence rules:</p>

<pre>  # 1 - use, before
  use Class::MakeMethods::Standard::Hash (
    'scalar'=&gt;['baz'] # baz() not seen yet, so we generate, install
  );
  sub baz { 1 } # Subsequent declaration overwrites it, with warning
  
  # 2 - use, after
  sub foo { 1 }
  use Class::MakeMethods::Standard::Hash (
    'scalar'=&gt;['foo'] # foo() is already declared, so has no effect
  );
  
  # 3 - use, after, Force
  sub bar { 1 }
  use Class::MakeMethods::Standard::Hash ( 
      -ForceInstall =&gt; 1, # Set flag for following methods...
    'scalar' =&gt; ['bar']   # ... now overwrites pre-existing bar()
  );
  
  # 4 - make, before
  Class::MakeMethods::Standard::Hash-&gt;make(
    'scalar'=&gt;['blip'] # blip() is already declared, so has no effect
  );
  sub blip { 1 } # Although lower than make(), this &quot;happens&quot; first
  
  # 5 - make, after, Force
  sub ping { 1 } 
  Class::MakeMethods::Standard::Hash-&gt;make(
      -ForceInstall =&gt; 1, # Set flag for following methods...
    'scalar' =&gt; ['ping']  # ... now overwrites pre-existing ping()
  );
</pre> <h3>Global Options</h3>
<p>Global options may be specified as an argument pair with a leading hyphen. (This distinguishes them from type names, which must be valid Perl subroutine names, and thus will never begin with a hyphen.)</p>
<p>use Class::MakeMethods::<i>MakerClass</i> ( <br/> '-<i>Param</i>' =&gt; <i>ParamValue</i>, <br/> '<i>MethodType</i>' =&gt; [ <i>Arguments</i> ], <i>...</i> <br/> );</p>
<p>Option settings apply to all subsequent method declarations within a single &quot;use&quot; or &quot;make&quot; call.</p>
<p>The below options allow you to control generation and installation of the requested methods. (Some subclasses may support additional options; see their documentation for details.)</p>
<dl> 
<dt>-TargetClass</dt> 
<dd>By default, the methods are installed in the first package in the <b>caller()</b> stack that is not a Class::MakeMethods subclass; this is generally the package in which your use or make statement was issued. To override this you can pass &quot;-TargetClass =&gt; <i>package</i>&quot; as initial arguments to &quot;use&quot; or &quot;make&quot;. <p>This allows you to construct or modify classes &quot;from the outside&quot;:</p>  <pre>  package main;
  
  use Class::MakeMethods::Basic::Hash( 
    -TargetClass =&gt; 'MyWidget',
    'new' =&gt; ['create'],
    'scalar' =&gt; ['foo', 'bar'],
  );
  
  $o = MyWidget-&gt;new( foo =&gt; 'Foozle' );
  print $o-&gt;foo();
    </pre> </dd> 
<dt>-MakerClass</dt> 
<dd>By default, meta-methods are looked up in the package you called use or make on. <p>You can override this by passing the &quot;-MakerClass&quot; flag, which allows you to switch packages for the remainder of the meta-method types and arguments.</p> <p>use Class::MakeMethods ( <br/> '-MakerClass'=&gt;'<i>MakerClass</i>', <br/> '<i>MethodType</i>' =&gt; [ <i>Arguments</i> ] <br/> );</p> <p>When specifying the MakerClass, you may provide either the trailing part name of a subclass inside of the &quot;Class::MakeMethods::&quot; namespace, or a full package name prefixed by &quot;::&quot;.</p> <p>For example, the following four statements are equivalent ways of declaring a Basic::Hash scalar method named 'foo':</p>  <pre>  use Class::MakeMethods::Basic::Hash ( 
    'scalar' =&gt; [ 'foo' ] 
  );
  
  use Class::MakeMethods ( 
    'Basic::Hash:scalar' =&gt; [ 'foo' ] 
  );
  
  use Class::MakeMethods ( 
    '-MakerClass'=&gt;'Basic::Hash', 
    'scalar' =&gt;  [ 'foo' ] 
  );
  
  use Class::MakeMethods ( 
    '-MakerClass'=&gt;'::Class::MakeMethods::Basic::Hash', 
    'scalar' =&gt;  [ 'foo' ] 
  );
    </pre> </dd> 
<dt>-ForceInstall</dt> 
<dd>By default, Class::MakeMethods will not install generated methods over any pre-existing methods in the target class. To override this you can pass &quot;-ForceInstall =&gt; 1&quot; as initial arguments to &quot;use&quot; or &quot;make&quot;. <p>Note that the &quot;use&quot; keyword acts as a BEGIN block, so a &quot;use&quot; at the top of a file will be executed before any subroutine declarations later in the file have been seen. (See &quot;About Precedence&quot; for additional discussion of this issue.)</p> </dd>
</dl> <h3>Mixing Method Types</h3>
<p>A single calling class can combine generated methods from different MakeMethods subclasses. In general, the only mixing that's problematic is combinations of methods which depend on different underlying object types, like using *::Hash and *::Array methods together -- the methods will be generated, but some of them are guaranteed to fail when called, depending on whether your object happens to be a blessed hashref or arrayref.</p>
<p>For example, it's common to mix and match various *::Hash methods, with a scattering of Global or Inheritable methods:</p>

<pre>  use Class::MakeMethods (
    'Basic::Hash:scalar'      =&gt; 'foo',
    'Composite::Hash:scalar'  =&gt; [ 'bar' =&gt; { post_rules =&gt; [] } ],
    'Standard::Global:scalar' =&gt; 'our_shared_baz'
  );
</pre> <h3>Declaration Syntax</h3>
<p>The following types of Simple declarations are supported:</p>
<ul> <li><i>generator_type</i> =&gt; '<i>method_name</i>'</li> <li><i>generator_type</i> =&gt; '<i>method_1</i> <i>method_2</i>...'</li> <li><i>generator_type</i> =&gt; [ '<i>method_1</i>', '<i>method_2</i>', ...]</li>
</ul>
<p>For a list of the supported values of <i>generator_type</i>, see &quot;STANDARD CLASSES&quot; in Class::MakeMethods::Docs::Catalog, or the documentation for each subclass.</p>
<p>For each method name you provide, a subroutine of the indicated type will be generated and installed under that name in your module.</p>
<p>Method names should start with a letter, followed by zero or more letters, numbers, or underscores.</p> <h3>Argument Normalization</h3>
<p>The following expansion rules are applied to argument pairs to enable the use of simple strings instead of arrays of arguments.</p>
<ul> <li>Each type can be followed by a single meta-method definition, or by a reference to an array of them.</li> <li>If the argument is provided as a string containing spaces, it is split and each word is treated as a separate argument.</li> <li>It the meta-method type string contains spaces, it is split and only the first word is used as the type, while the remaining words are placed at the front of the argument list.</li>
</ul>
<p>For example, the following statements are equivalent ways of declaring a pair of Basic::Hash scalar methods named 'foo' and 'bar':</p>

<pre>  use Class::MakeMethods::Basic::Hash ( 
    'scalar' =&gt; [ 'foo', 'bar' ], 
  );
  
  use Class::MakeMethods::Basic::Hash ( 
    'scalar' =&gt; 'foo', 
    'scalar' =&gt; 'bar', 
  );
  
  use Class::MakeMethods::Basic::Hash ( 
    'scalar' =&gt; 'foo bar', 
  );
  
  use Class::MakeMethods::Basic::Hash ( 
    'scalar foo' =&gt; 'bar', 
  );
</pre>
<p>(The last of these is clearly a bit peculiar and potentially misleading if used as shown, but it enables advanced subclasses to provide convenient formatting for declarations with defaults or modifiers, such as 'Template::Hash:scalar --private' =&gt; 'foo', discussed elsewhere.)</p> <h3>Parameter Syntax</h3>
<p>The Standard syntax also provides several ways to optionally associate a hash of additional parameters with a given method name.</p>
<ul> <li><i>generator_type</i> =&gt; [ <br/> '<i>method_1</i>' =&gt; { <i>param</i>=&gt;<i>value</i>... }, <i>...</i> <br/> ] <p>A hash of parameters to use just for this method name.</p> <p>(Note: to prevent confusion with self-contained definition hashes, described below, parameter hashes following a method name must not contain the key 'name'.)</p> </li> <li><i>generator_type</i> =&gt; [ <br/> [ '<i>method_1</i>', '<i>method_2</i>', ... ] =&gt; { <i>param</i>=&gt;<i>value</i>... } <br/> ] <p>Each of these method names gets a copy of the same set of parameters.</p> </li> <li><i>generator_type</i> =&gt; [ <br/> { 'name'=&gt;'<i>method_1</i>', <i>param</i>=&gt;<i>value</i>... }, <i>...</i> <br/> ] <p>By including the reserved parameter 'name', you create a self-contained declaration with that name and any associated hash values.</p> </li>
</ul>
<p>Simple declarations, as shown in the prior section, are treated as if they had an empty parameter hash.</p> <h3>Default Parameters</h3>
<p>A set of default parameters to be used for several declarations may be specified using any of the following types of arguments to a method generator call:</p>
<ul> <li><i>generator_type</i> =&gt; [ <br/> '-<i>param</i>' =&gt; '<i>value</i>', '<i>method_1</i>', '<i>method_2</i>', <i>...</i> <br/> ] <p>Set a default value for the specified parameter to be passed to all subsequent declarations.</p> </li> <li><i>generator_type</i> =&gt; [ <br/> '--' =&gt; { '<i>param</i>' =&gt; '<i>value</i>', ... }, '<i>method_1</i>', '<i>method_2</i>', <i>...</i> <br/> ] <p>Set default values for one or more parameters to be passed to all subsequent declarations. Equivalent to a series of '-<i>param</i>' =&gt; '<i>value</i>' pairs for each pair in the referenced hash.</p> </li> <li><i>generator_type</i> =&gt; [ <br/> '--<i>special_param</i>', '<i>method_1</i>', '<i>method_2</i>', <i>...</i> <br/> ] <p>Appends to the default value for a special parameter named &quot;--&quot;. This parameter is currently only used by some subclasses; for details see Class::MakeMethods::Template</p> </li>
</ul>
<p>Parameters set in these ways are passed to each declaration that follows it until the end of the method-generator argument array, or until overridden by another declaration. Parameters specified in a hash for a specific method name, as discussed above, will override the defaults of the same name for that particular method.</p> <h2>DIAGNOSTICS</h2>
<p>The following warnings and errors may be produced when using Class::MakeMethods to generate methods. (Note that this list does not include run-time messages produced by calling the generated methods.)</p>
<p>These messages are classified as follows (listed in increasing order of desperation):</p>

<pre>    (Q) A debugging message, only shown if $CONTEXT{Debug} is true
    (W) A warning.
    (D) A deprecation.
    (F) A fatal error in caller's use of the module.
    (I) An internal problem with the module or subclasses.
</pre>
<p>Portions of the message which may vary are denoted with a %s.</p>
<dl> 
<dt>Can't interpret meta-method template: argument is empty or undefined</dt> 
<dd>(F)</dd> 
<dt>Can't interpret meta-method template: unknown template name '%s'</dt> 
<dd>(F)</dd> 
<dt>Can't interpret meta-method template: unsupported template type '%s'</dt> 
<dd>(F)</dd> 
<dt>Can't make method %s(): template specifies unknown behavior '%s'</dt> 
<dd>(F)</dd> 
<dt>Can't parse meta-method declaration: argument is empty or undefined</dt> 
<dd>(F) You passed an undefined value or an empty string in the list of meta-method declarations to use or make.</dd> 
<dt>Can't parse meta-method declaration: missing name attribute.</dt> 
<dd>(F) You included an hash-ref-style meta-method declaration that did not include the required name attribute. You may have meant this to be an attributes hash for a previously specified name, but if so we were unable to locate it.</dd> 
<dt>Can't parse meta-method declaration: unknown template name '%s'</dt> 
<dd>(F) You included a template specifier of the form '-<i>template_name</i>' in a the list of meta-method declaration, but that template is not available.</dd> 
<dt>Can't parse meta-method declaration: unsupported declaration type '%s'</dt> 
<dd>(F) You included an unsupported type of value in a list of meta-method declarations.</dd> 
<dt>Compilation error: %s</dt> 
<dd>(I)</dd> 
<dt>Not an interpretable meta-method: '%s'</dt> 
<dd>(I)</dd> 
<dt>Odd number of arguments passed to %s make</dt> 
<dd>(F) You specified an odd number of arguments in a call to use or make. The arguments should be key =&gt; value pairs.</dd> 
<dt>Unable to compile generated method %s(): %s</dt> 
<dd>(I) The install_methods subroutine attempted to compile a subroutine by calling eval on a provided string, which failed for the indicated reason, usually some type of Perl syntax error.</dd> 
<dt>Unable to dynamically load $package: $%s</dt> 
<dd>(F)</dd> 
<dt>Unable to install code for %s() method: '%s'</dt> 
<dd>(I) The install_methods subroutine was passed an unsupported value as the code to install for the named method.</dd> 
<dt>Unexpected return value from compilation of %s(): '%s'</dt> 
<dd>(I) The install_methods subroutine attempted to compile a subroutine by calling eval on a provided string, but the eval returned something other than than the code ref we expect.</dd> 
<dt>Unexpected return value from meta-method constructor %s: %s</dt> 
<dd>(I) The requested method-generator was invoked, but it returned an unacceptable value.</dd>
</dl> <h2>EXTENDING</h2>
<p>Class::MakeMethods can be extended by creating subclasses that define additional meta-method types. Callers then select your subclass using any of the several techniques described above.</p> <h3>Creating A Subclass</h3>
<p>The beginning of a typical extension might look like the below:</p>

<pre>  package My::UpperCaseMethods;
  use strict;
  use Class::MakeMethods '-isasubclass';
  
  sub my_method_type { ... }
</pre>
<p>You can name your subclass anything you want; it does not need to begin with Class::MakeMethods.</p>
<p>The '-isasubclass' flag is a shortcut that automatically puts Class::MakeMethods into your package's @ISA array so that it will inherit the <b>import()</b> and <b>make()</b> class methods. If you omit this flag, you will need to place the superclass in your @ISA explicitly.</p>
<p>Typically, the subclass should <b>not</b> inherit from Exporter; both Class::MakeMethods and Exporter are based on inheriting an import class method, and getting a subclass to support both would require additional effort.</p> <h3>Naming Method Types</h3>
<p>Each type of method that can be generated is defined in a subroutine of the same name. You can give your meta-method type any name that is a legal subroutine identifier.</p>
<p>(Names beginning with an underscore, and the names &quot;import&quot; and &quot;make&quot;, are reserved for internal use by Class::MakeMethods.)</p>
<p>If you plan on distributing your extension, you may wish to follow the &quot;Naming Convention for Generated Method Types&quot; described above to facilitate reuse by others.</p> <h3>Implementation Options</h3>
<p>Each method generation subroutine can be implemented in any one of the following ways:</p>
<ul> <li>Subroutine Generation <p>Returns a list of subroutine name/code pairs.</p> <p>The code returned may either be a coderef, or a string containing Perl code that can be evaled and will return a coderef. If the eval fails, or anything other than a coderef is returned, then Class::MakeMethods croaks.</p> <p>For example a simple sub-class with a method type upper_case_get_set that generates an accessor method for each argument provided might look like this:</p>  <pre>  package My::UpperCaseMethods;
  use Class::MakeMethods '-isasubclass';
  
  sub uc_scalar {
    my $class = shift;
    map { 
      my $name = $_;
      $name =&gt; sub {
        my $self = shift;
        if ( scalar @_ ) { 
          $self-&gt;{ $name } = uc( shift ) 
        } else {
          $self-&gt;{ $name };
        }
      }
    } @_;
  }
    </pre> <p>Callers could then generate these methods as follows:</p>  <pre>  use My::UpperCaseMethods ( 'uc_scalar' =&gt; 'foo' );
    </pre> </li> <li>Aliasing <p>Returns a string containing a different meta-method type to use for those same arguments.</p> <p>For example a simple sub-class that defines a method type stored_value might look like this:</p>  <pre>  package My::UpperCaseMethods;
  use Class::MakeMethods '-isasubclass';
  sub regular_scalar { return 'Basic::Hash:scalar' }
    </pre> <p>And here's an example usage:</p>  <pre>  use My::UpperCaseMethods ( 'regular_scalar' =&gt; [ 'foo' ] );
    </pre> </li> <li>Rewriting <p>Returns one or more array references with different meta-method types and arguments to use.</p> <p>For example, the below meta-method definition reviews the name of each method it's passed and creates different types of meta-methods based on whether the declared name is in all upper case:</p>  <pre>  package My::UpperCaseMethods;
  use Class::MakeMethods '-isasubclass';
  sub auto_detect { 
    my $class = shift;
    my @rewrite = ( [ 'Basic::Hash:scalar' ], 
                    [ '::My::UpperCaseMethods:uc_scalar' ] );
    foreach ( @_ ) {
      my $name_is_uppercase = ( $_ eq uc($_) ) ? 1 : 0;
      push @{ $rewrite[ $name_is_uppercase ] }, $_
    }
    return @rewrite;
  }
    </pre> <p>The following invocation would then generate a regular scalar accessor method foo, and a uc_scalar method BAR:</p>  <pre>  use My::UpperCaseMethods ( 'auto_detect' =&gt; [ 'foo', 'BAR' ] );
    </pre> </li> <li>Generator Object <p>Returns an object with a method named make_methods which will be responsible for returning subroutine name/code pairs.</p> <p>See Class::MakeMethods::Template for an example.</p> </li> <li>Self-Contained <p>Your code may do whatever it wishes, and return an empty list.</p> </li>
</ul> <h3>Access to Options</h3>
<p>Global option values are available through the <b>_context()</b> class method at the time that method generation is being performed.</p>

<pre>  package My::Maker;
  sub my_methodtype {
    my $class = shift;
    warn &quot;Installing in &quot; . $class-&gt;_context('TargetClass');
    ...
  }
</pre>
<ul> <li>TargetClass <p>Class into which code should be installed.</p> </li> <li>MakerClass <p>Which subclass of Class::MakeMethods will generate the methods?</p> </li> <li>ForceInstall <p>Controls whether generated methods will be installed over pre-existing methods in the target package.</p> </li>
</ul> <h2>SEE ALSO</h2> <h3>License and Support</h3>
<p>For distribution, installation, support, copyright and license information, see Class::MakeMethods::Docs::ReadMe.</p> <h3>Package Documentation</h3>
<p>A collection of sample uses is available in Class::MakeMethods::Docs::Examples.</p>
<p>See the documentation for each family of subclasses:</p>
<ul> <li>Class::MakeMethods::Basic</li> <li>Class::MakeMethods::Standard</li> <li>Class::MakeMethods::Composite</li> <li>Class::MakeMethods::Template</li>
</ul>
<p>A listing of available method types from each of the different subclasses is provided in Class::MakeMethods::Docs::Catalog.</p> <h3>Related Modules</h3>
<p>For a brief survey of the numerous modules on CPAN which offer some type of method generation, see Class::MakeMethods::Docs::RelatedModules.</p>
<p>In several cases, Class::MakeMethods provides functionality closely equivalent to that of an existing module, and emulator modules are provided to map the existing module's interface to that of Class::MakeMethods. See Class::MakeMethods::Emulator for more information.</p>
<p>If you have used Class::MethodMaker, you will note numerous similarities between the two. Class::MakeMethods is based on Class::MethodMaker, but has been substantially revised in order to provide a range of new features. Backward compatibility and conversion documentation is provded in Class::MakeMethods::Emulator::MethodMaker.</p> <h3>Perl Docs</h3>
<p>See perlboot for a quick introduction to objects for beginners. For an extensive discussion of various approaches to class construction, see perltoot and perltootc (called perltootc in the most recent versions of Perl).</p>
<p>See &quot;Making References&quot; in perlref, point 4 for more information on closures. (FWIW, I think there's a big opportunity for a &quot;perlfunt&quot; podfile bundled with Perl in the tradition of &quot;perlboot&quot; and &quot;perltoot&quot;, exploring the utility of function references, callbacks, closures, and continuations... There are a bunch of useful references available, but not a good overview of how they all interact in a Perlish way.)</p>

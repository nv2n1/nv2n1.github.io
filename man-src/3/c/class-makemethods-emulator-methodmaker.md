---
title: "Class::MakeMethods::Emulator::MethodMaker(3)"
name: "class-makemethods-emulator-methodmaker"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-emulator-methodmaker/"
description: "Class::MakeMethods::Emulator::MethodMaker – Emulate Class::MethodMaker"
---

<p>Class::MakeMethods::Emulator::MethodMaker – Emulate Class::MethodMaker</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Emulator::MethodMaker( 
    new_with_init =&gt; 'new',
    get_set       =&gt; [ qw / foo bar baz / ];
  );
  ... OR ...
  package MyObject;
  use Class::MakeMethods::Emulator::MethodMaker '-take_namespace';
  use Class::MethodMaker ( 
    new_with_init =&gt; 'new',
    get_set       =&gt; [ qw / foo bar baz / ];
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides emulation of Class::MethodMaker, using the Class::MakeMethods framework.</p>
<p>Although originally based on Class::MethodMaker, the calling convention for Class::MakeMethods differs in a variety of ways; most notably, the names given to various types of methods have been changed, and the format for specifying method attributes has been standardized. This package uses the aliasing capability provided by Class::MakeMethods, defining methods that modify the declaration arguments as necessary and pass them off to various subclasses of Class::MakeMethods.</p> <h2>COMPATIBILITY</h2>
<p>Full compatibility is maintained with version 1.03; some of the changes in versions 1.04 through 1.10 are not yet included.</p>
<p>The test suite from Class::MethodMaker version 1.10 is included with this package, in the t/emulator_class_methodmaker/ directory. The unsupported tests have names ending in &quot;.todo&quot;.</p>
<p>The tests are unchanged from those in the Class::MethodMaker distribution, except for the substitution of &quot;Class::MakeMethods::Emulator::MethodMaker&quot; in the place of &quot;Class::MethodMaker&quot;.</p>
<p>In cases where earlier distributions of Class::MethodMaker contained a different version of a test, it is also included. (Note that version 0.92's get_concat returned '' for empty values, but in version 0.96 this was changed to undef; this emulator follows the later behavior. To avoid &quot;use of undefined value&quot; warnings from the 0.92 version of get_concat.t, that test has been modified by appending a new flag after the name, 'get_concat --noundef', which restores the earlier behavior.)</p> <h2>USAGE</h2>
<p>There are several ways to call this emulation module:</p>
<ul> <li>Direct Access <p>Replace occurrences in your code of &quot;Class::MethodMaker&quot; with &quot;Class::MakeMethods::Emulator::MethodMaker&quot;.</p> </li> <li>Install Emulation <p>If you &quot;use Class::MakeMethods::Emulator::MethodMaker '-take_namespace'&quot;, the Class::MethodMaker namespace will be aliased to this package, and calls to the original package will be transparently handled by this emulator.</p> <p>To remove the emulation aliasing, call &quot;use Class::MakeMethods::Emulator::MethodMaker '-release_namespace'&quot;.</p> <p><b>Note:</b> This affects <b>all</b> subsequent uses of Class::MethodMaker in your program, including those in other modules, and might cause unexpected effects.</p> </li> <li>The -sugar Option <p>Passing '-sugar' as the first argument in a use or import call will cause the 'methods' package to be declared as an alias to this one.</p> <p>This allows you to write declarations in the following manner.</p>  <pre>  use Class::MakeMethods::Emulator::MethodMaker '-sugar';
  make methods
    get_set =&gt; [ qw / foo bar baz / ],
    list    =&gt; [ qw / a b c / ];
    </pre> <p><b>Note:</b> This feature is deprecated in Class::MethodMaker version 0.96 and later.</p> </li>
</ul> <h2>METHOD CATALOG</h2>
<p><b>NOTE:</b> The documentation below is derived from version 1.02 of Class::MethodMaker. Class::MakeMethods::Emulator::MethodMaker provides support for all of the features and examples shown below, with no changes required.</p> <h2>CONSTRUCTOR METHODS</h2> <h3>new</h3>
<p>Equivalent to Class::MakeMethods 'Template::Hash:new --with_values'.</p> <h3>new_with_init</h3>
<p>Equivalent to Class::MakeMethods 'Template::Hash:new --with_init'.</p> <h3>new_hash_init</h3>
<p>Equivalent to Class::MakeMethods 'Template::Hash:new --instance_with_methods'.</p> <h3>new_with_args</h3>
<p>Equivalent to Class::MakeMethods 'Template::Hash:new --with_values'.</p> <h3>copy</h3>
<p>Equivalent to Class::MakeMethods 'Template::Hash:new --copy_with_values'.</p> <h2>SCALAR ACCESSORS</h2> <h3>get_set</h3>
<p>Basically equivalent to Class::MakeMethods 'Template::Hash:scalar', except that various arguments are intercepted and converted into the parallel Class::MakeMethods::Template interface declarations.</p> <h3>get_concat</h3>
<p>Equivalent to Class::MakeMethods 'Template::Hash:string' with a special interface declaration that provides the get_concat and clear behaviors.</p> <h3>counter</h3>
<p>Equivalent to Class::MakeMethods 'Template::Hash:number --counter'.</p> <h2>OBJECT ACCESSORS</h2>
<p>Basically equivalent to Class::MakeMethods 'Template::Hash:object' with an declaration that provides the &quot;delete_x&quot; interface. Due to a difference in expected argument syntax, the incoming arguments are revised before being delegated to Template::Hash:object.</p> <h3>object_list</h3>
<p>Basically equivalent to Class::MakeMethods 'Template::Hash:object_list' with an declaration that provides the relevant helper methods. Due to a difference in expected argument syntax, the incoming arguments are revised before being delegated to Template::Hash:object_list.</p> <h3>forward</h3>
<p>Basically equivalent to Class::MakeMethods 'Template::Universal:forward_methods'. Due to a difference in expected argument syntax, the incoming arguments are revised before being delegated to Template::Universal:forward_methods.</p>

<pre>  forward =&gt; [ comp =&gt; 'method1', comp2 =&gt; 'method2' ]
</pre>
<p>Define pass-through methods for certain fields. The above defines that method &quot;method1&quot; will be handled by component &quot;comp&quot;, whilst method &quot;method2&quot; will be handled by component &quot;comp2&quot;.</p> <h2>REFERENCE ACCESSORS</h2> <h3>list</h3>
<p>Equivalent to Class::MakeMethods 'Template::Hash:array' with a custom method naming interface.</p> <h3>hash</h3>
<p>Equivalent to Class::MakeMethods 'Template::Hash:hash' with a custom method naming interface.</p> <h3>tie_hash</h3>
<p>Equivalent to Class::MakeMethods 'Template::Hash:tiedhash' with a custom method naming interface.</p> <h3>hash_of_lists</h3>
<p>Equivalent to Class::MakeMethods 'Template::Hash:hash_of_arrays', or if the -static flag is present, to 'Template::Static:hash_of_arrays'.</p> <h2>STATIC ACCESSORS</h2> <h3>static_get_set</h3>
<p>Equivalent to Class::MakeMethods 'Template::Static:scalar' with a custom method naming interface.</p> <h3>static_list</h3>
<p>Equivalent to Class::MakeMethods 'Template::Static:array' with a custom method naming interface.</p> <h3>static_hash</h3>
<p>Equivalent to Class::MakeMethods 'Template::Static:hash' with a custom method naming interface.</p> <h2>GROUPED ACCESSORS</h2> <h3>boolean</h3>
<p>Equivalent to Class::MakeMethods 'Template::Static:bits' with a custom method naming interface.</p> <h3>grouped_fields</h3>
<p>Creates get/set methods like get_set but also defines a method which returns a list of the slots in the group.</p>

<pre>  use Class::MakeMethods::Emulator::MethodMaker
    grouped_fields =&gt; [
      some_group =&gt; [ qw / field1 field2 field3 / ],
    ];
</pre>
<p>Its argument list is parsed as a hash of group-name =&gt; field-list pairs. Get-set methods are defined for all the fields and a method with the name of the group is defined which returns the list of fields in the group.</p> <h3>struct</h3>
<p>Equivalent to Class::MakeMethods 'Template::Hash::struct'.</p>
<p><b>Note:</b> This feature is included but not documented in Class::MethodMaker version 1.</p> <h2>INDEXED ACCESSORS</h2> <h3>listed_attrib</h3>
<p>Equivalent to Class::MakeMethods 'Template::Flyweight:boolean_index' with a custom method naming interface.</p> <h3>key_attrib</h3>
<p>Equivalent to Class::MakeMethods 'Template::Hash:string_index'.</p> <h3>key_with_create</h3>
<p>Equivalent to Class::MakeMethods 'Template::Hash:string_index --find_or_new'.</p> <h2>CODE ACCESSORS</h2> <h3>code</h3>
<p>Equivalent to Class::MakeMethods 'Template::Hash:code'.</p> <h3>method</h3>
<p>Equivalent to Class::MakeMethods 'Template::Hash:code --method'.</p> <h3>abstract</h3>
<p>Equivalent to Class::MakeMethods 'Template::Universal:croak --abstract'.</p> <h2>ARRAY CONSTRUCTOR AND ACCESSORS</h2> <h3>builtin_class (EXPERIMENTAL)</h3>
<p>Equivalent to Class::MakeMethods 'Template::StructBuiltin:builtin_isa' with a modified argument order.</p> <h2>CONVERSION</h2>
<p>If you wish to convert your code from use of the Class::MethodMaker emulator to direct use of Class::MakeMethods, you will need to adjust the arguments specified in your &quot;use&quot; or &quot;make&quot; calls.</p>
<p>Often this is simply a matter of replacing the names of aliased method-types listed below with the new equivalents.</p>
<p>For example, suppose that you code contained the following declaration:</p>

<pre>  use Class::MethodMaker ( 
    counter =&gt; [ 'foo' ]
  );
</pre>
<p>Consulting the listings below you can find that &quot;counter&quot; is an alias for &quot;Hash:number --counter&quot; and you could thus revise your declaration to read:</p>

<pre>  use Class::MakeMethods ( 
    'Hash:number --counter' =&gt; [ 'foo' ] 
  );
</pre>
<p>However, note that those methods marked &quot;(with custom interface)&quot; below have a different default naming convention for helper methods in Class::MakeMethods, and you will need to either supply a similar interface or alter your module's calling interface.</p>
<p>Also note that the &quot;forward&quot;, &quot;object&quot;, and &quot;object_list&quot; method types, marked &quot;(with modified arguments)&quot; below, require their arguments to be specified differently.</p>
<p>See Class::MakeMethods::Template::Generic for more information about the default interfaces of these method types.</p> <h3>Hash methods</h3>
<p>The following equivalencies are declared for old meta-method names that are now handled by the Hash implementation:</p>

<pre>  new              'Template::Hash:new --with_values'
  new_with_init    'Template::Hash:new --with_init'
  new_hash_init    'Template::Hash:new --instance_with_methods'
  copy             'Template::Hash:copy'
  get_set          'Template::Hash:scalar' (with custom interfaces)
  counter          'Template::Hash:number --counter'
  get_concat       'Template::Hash:string --get_concat' (with custom interface)
  boolean          'Template::Hash:bits' (with custom interface)
  list             'Template::Hash:array' (with custom interface)
  struct           'Template::Hash:struct'
  hash             'Template::Hash:hash' (with custom interface)
  tie_hash         'Template::Hash:tiedhash' (with custom interface)
  hash_of_lists    'Template::Hash:hash_of_arrays'
  code             'Template::Hash:code'
  method           'Template::Hash:code --method'
  object           'Template::Hash:object' (with custom interface and modified arguments)
  object_list      'Template::Hash:array_of_objects' (with custom interface and modified arguments)
  key_attrib       'Template::Hash:string_index'
  key_with_create  'Template::Hash:string_index --find_or_new'
</pre> <h3>Static methods</h3>
<p>The following equivalencies are declared for old meta-method names that are now handled by the Static implementation:</p>

<pre>  static_get_set   'Template::Static:scalar' (with custom interface)
  static_hash      'Template::Static:hash' (with custom interface)
</pre> <h3>Flyweight method</h3>
<p>The following equivalency is declared for the one old meta-method name that us now handled by the Flyweight implementation:</p>

<pre>  listed_attrib   'Template::Flyweight:boolean_index'
</pre> <h3>Struct methods</h3>
<p>The following equivalencies are declared for old meta-method names that are now handled by the Struct implementation:</p>

<pre>  builtin_class   'Template::Struct:builtin_isa'
</pre> <h3>Universal methods</h3>
<p>The following equivalencies are declared for old meta-method names that are now handled by the Universal implementation:</p>

<pre>  abstract         'Template::Universal:croak --abstract'
  forward          'Template::Universal:forward_methods' (with modified arguments)
</pre> <h2>EXTENDING</h2>
<p>In order to enable third-party subclasses of MethodMaker to run under this emulator, several aliases or stub replacements are provided for internal Class::MethodMaker methods which have been eliminated or renamed.</p>
<ul> <li>install_methods - now simply return the desired methods</li> <li>find_target_class - now passed in as the target_class attribute</li> <li>ima_method_maker - no longer supported; use target_class instead</li>
</ul> <h2>BUGS</h2>
<p>This module aims to provide a 100% compatible drop-in replacement for Class::MethodMaker; if you detect a difference when using this emulation, please inform the author.</p> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Emulator for more about this family of subclasses.</p>
<p>See Class::MethodMaker for more information about the original module.</p>
<p>A good introduction to Class::MethodMaker is provided by pages 222-234 of <i>Object Oriented Perl</i>, by Damian Conway (Manning, 1999).</p>

<pre>  http://www.browsebooks.com/Conway/
</pre>

---
title: "ExtUtils::XSpp::Node::Function(3)"
name: "extutils-xspp-node-function"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-node-function/"
description: "ExtUtils::XSpp::Node::Function – Node representing a function"
---

<p>ExtUtils::XSpp::Node::Function – Node representing a function</p> <h2>DESCRIPTION</h2>
<p>An ExtUtils::XSpp::Node subclass representing a single function declaration such as</p>

<pre>  int foo();
</pre>
<p>More importantly, ExtUtils::XSpp::Node::Method inherits from this class, so all in here equally applies to method nodes.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::XSpp::Node::Function&quot;.</p>
<p>Named parameters: &quot;cpp_name&quot; indicating the C++ name of the function, &quot;perl_name&quot; indicating the Perl name of the function (defaults to the same as &quot;cpp_name&quot;), &quot;arguments&quot; can be a reference to an array of &quot;ExtUtils::XSpp::Node::Argument&quot; objects and finally &quot;ret_type&quot; indicates the (C++) return type of the function.</p>
<p>Additionally, there are several optional decorators for a function declaration (see ExtUtils::XSpp for a list). These can be passed to the constructor as &quot;code&quot;, &quot;cleanup&quot;, &quot;postcall&quot;, and &quot;catch&quot;. &quot;catch&quot; is special in that it must be a reference to an array of class names.</p> <h3>resolve_typemaps</h3>
<p>Fetches the ExtUtils::XSpp::Typemap object for the return type and the arguments from the typemap registry and stores a reference to those objects.</p> <h3>resolve_exceptions</h3>
<p>Fetches the ExtUtils::XSpp::Exception object for the %catch directives associated with this function.</p> <h3>add_exception_handlers</h3>
<p>Adds a list of exception names to the list of exception handlers. This is mainly called by a class' &quot;add_methods&quot; method. If the function is hard-wired to have no exception handlers, any extra handlers from the class are ignored.</p> <h3>print_declaration</h3>
<p>Returns a string with a C++ method declaration for the node.</p> <h3>perl_function_name</h3>
<p>Returns the name of the Perl function to generate.</p> <h3>is_method</h3>
<p>Returns whether the object at hand is a method. Hard-wired to be false for &quot;ExtUtils::XSpp::Node::Function&quot; object, but overridden in the ExtUtils::XSpp::Node::Method sub-class.</p> <h3>has_argument_with_length</h3>
<p>Returns true if the function has any argument that uses the XS length feature.</p> <h2>ACCESSORS</h2> <h3>cpp_name</h3>
<p>Returns the C++ name of the function.</p> <h3>perl_name</h3>
<p>Returns the Perl name of the function (defaults to same as C++).</p> <h3>set_perl_name</h3>
<p>Sets the Perl name of the function.</p> <h3>arguments</h3>
<p>Returns the internal array reference of ExtUtils::XSpp::Node::Argument objects that represent the function arguments.</p> <h3>ret_type</h3>
<p>Returns the C++ return type.</p> <h3>code</h3>
<p>Returns the %code decorator if any.</p> <h3>set_code</h3>
<p>Sets the implementation for the method call (equivalent to using %code); takes the code as an array reference containing the lines.</p> <h3>cleanup</h3>
<p>Returns the %cleanup decorator if any.</p> <h3>postcall</h3>
<p>Returns the %postcall decorator if any.</p> <h3>catch</h3>
<p>Returns the set of exception types that were associated with the function via %catch. (array reference)</p> <h3>aliases</h3>
<p>Returns a hashref of &quot;name =&gt; position&quot; function name aliases (see %alias and perlxs ALIAS keyword). Does not include the main function name.</p> <h3>set_static</h3>
<p>Sets the &quot;static&quot;-ness attribute of the function. Can be either undef (i.e. not static), &quot;package_static&quot;, or &quot;class_static&quot;.</p> <h3>package_static</h3>
<p>Returns whether the function is package static. A package static function can be invoked as:</p>

<pre>    My::Package::Function( ... );
</pre> <h3>class_static</h3>
<p>Returns whether the function is class static. A class static function can be invoked as:</p>

<pre>    My::Package-&gt;Function( ... );
</pre> <h3>ret_typemap</h3>
<p>Returns the typemap for the return value of the function.</p> <h3>set_ret_typemap( typemap )</h3>
<p>Sets the typemap for the return value of the function.</p> <h3>arg_typemap( index )</h3>
<p>Returns the typemap for one function arguments.</p> <h3>set_arg_typemap( index, typemap )</h3>
<p>Sets the typemap for one function argument.</p>

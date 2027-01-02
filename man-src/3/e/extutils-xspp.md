---
title: "ExtUtils::XSpp(3)"
name: "extutils-xspp"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp/"
description: "ExtUtils::XSpp – XS for C++"
---

<p>ExtUtils::XSpp – XS for C++</p> <h2>SYNOPSIS</h2>
<pre><code>  xspp [--typemap=typemap.xsp [--typemap=typemap2.xsp]]
       [--xsubpp[=/path/to/xsubpp] [--xsubpp-args="xsubpp args"]
       Foo.xsp</code></pre><p>or</p><pre><code>  perl -MExtUtils::XSpp::Cmd -e xspp -- &lt;xspp options and arguments&gt;</code></pre><p>In Foo.xs</p><pre><code>  INCLUDE_COMMAND: $^X -MExtUtils::XSpp::Cmd -e xspp -- &lt;xspp options/arguments&gt;</code></pre><p>Using "ExtUtils::XSpp::Cmd" is equivalent to using the "xspp" command line script, except that there is no guarantee for "xspp" to be installed in the system PATH.</p><h2>OVERVIEW</h2>
<p>XS++ is just a thin layer over plain XS, hence to use it you are supposed to know, at the very least, C++ and XS.</p>
<p>This means that you may need typemaps for <b>both</b> the normal XS pre-processor <i>xsubpp</i> and the XS++ pre-processor <i>xspp</i>. More on that in the <i>TYPEMAPS</i> section below.</p> <h2>COMMAND LINE</h2> <h3>&quot;--typemap=/path/to/typemap.xsp&quot;</h3>
<p>Can be specified multiple times to process additional typemap files before the main XS++ input files. Typemap files are processed the same way as regular XS++ files, except that output code is discarded.</p> <h3>&quot;--xsubpp[=/path/to/xsubpp]&quot;</h3>
<p>If specified, XS++ will run <i>xsubpp</i> after processing the XS++ input file. If the path to <i>xsubpp</i> is not specified, <i>xspp</i> expects to find it in the system PATH.</p> <h3>&quot;--xsubpp-args=&quot;extra xsubpp args&quot;&quot;</h3>
<p>Can be used to pass additional command line arguments to <i>xsubpp</i>.</p> <h2>TYPEMAPS</h2> <h3>Ordinary XS typemaps</h3>
<p>To recap, <i>ordinary</i> XS typemaps do the following three things:</p>
<ul> <li>Associate a C type with an identifier such as T_FOO or O_FOO (which we'll call <i>XS type</i> here).</li> <li>Define an INPUT mapping for converting a Perl data structure to the aforementioned C type.</li> <li>Define an OUTPUT mapping for converting the C data structure back into a Perl data structure.</li>
</ul>
<p>These are still required in the context of XS++. There are some helpers to take away the tedium, but I'll get to that later. For XS++, there's another layer of typemaps. The following section will discuss those.</p> <h3>XS++ typemaps</h3>
<p>There is nothing special about XS++ typemap files (i.e. you can put typemaps directly in your <i>.xsp</i> file), but it is handy to have common typemaps in a separate file, typically called <i>typemap.xsp</i> to avoid duplication.</p>

<pre>  %typemap{&lt;C++ type&gt;}{simple};
</pre>
<p>Just let XS++ know that this is a valid type, the type will be passed unchanged to XS code <b>except</b> that any &quot;const&quot; qualifiers will be stripped.</p>

<pre>  %typemap{&lt;C++ reference type&gt;}{reference};
</pre>
<p>Handle C++ references: the XS variable will be declared as a pointer, and it will be explicitly dereferenced in the function call. If it is used in the return value, the function will create <b>copy</b> of the returned value using a copy constructor.</p>
<p>As a shortcut for the common case of declaring both of the above for a given type, you may use</p>

<pre>  %typemap{&lt;C++ type&gt;};
</pre>
<p>Which has the same effect as:</p>

<pre>  %typemap{&lt;C++ type&gt;}{simple};
  %typemap{&lt;C++ type&gt;&amp;}{reference};
</pre>
<p>For more control over the type mapping, you can use the &quot;parsed&quot; variant as follows.</p>

<pre>  %typemap{&lt;C++ type 1&gt;}{parsed}{%&lt;C++ type 2&gt;%};
</pre>
<p>When &quot;C++ type 1&quot; is used, replace it with &quot;C++ type 2&quot; in the generated XS code.</p>

<pre>  %typemap{&lt;C++ type&gt;}{parsed}{
      %cpp_type{%&lt;C++ type 2&gt;%};
      %call_function_code{% $CVar = new Foo( $Call ) %};
      %cleanup_code{% ... %};
      %precall_code{% ... %};
      # use only one of the following
      %output_code{% $PerlVar = newSViv( $CVar ) %};
      %output_list{% PUTBACK; XPUSHi( $CVar ); SPAGAIN %};
  };
</pre>
<p>Is a more flexible form for the &quot;parsed&quot; typemap. All the parameters are optional.</p>
<dl> 
<dt>cpp_type</dt> 
<dd>Specifies the C++ type used for the variable declaration in the generated XS code. <p>If not specified defaults to the type specified in the typemap.</p> </dd> 
<dt>call_function_code</dt> 
<dd>Used when the typemap applies to the return value of the function. <p>Specifies the code to use in the function call. The special variables $Call and $CVar are replaced with the actual call code and the name of the C++ return variable.</p> </dd> 
<dt>output_code</dt> 
<dd>Used when the typemap applies to the return value of the function. See also %output_list. <p>Specifies the code emitted right after the function call to convert the C++ return value into a Perl return value. The special variable $CVar is replaced with the C++ return variable name.</p> </dd> 
<dt>cleanup_code</dt> 
<dd>Used when the typemap applies to the return value of the function. <p>Specifies some code emitted after output value processing. The special variables $PerlVar and $CVar are replaced with the names of the C++ variables containing the Perl scalar and the corresponding C++ value.</p> </dd> 
<dt>precall_code</dt> 
<dd>Used when the typemap applies to a parameter. <p>Specifies some code emitted after argument processing and before calling the C++ method. The special variables $PerlVar and $CVar are replaced with the names of the C++ variables containing the Perl scalar and the corresponding C++ value.</p> </dd> 
<dt>output_list</dt> 
<dd>Used when the typemap applies to the return value of the function, as an alternative to %output_code. <p>Specifies some code that manipulates the Perl stack directly in order to return a list. The special variable $CVar is replaced with the C++ name of the output variable.</p> <p>The code must use PUTBACK/SPAGAIN if appropriate.</p> </dd>
</dl> <h3>Putting all the typemaps together</h3>
<p>In summary, the XS++ typemaps (optionally) give you much more control over the type conversion code that's generated for your XSUBs. But you still need to let the XS compiler know how to map the C types to Perl and back using the XS typemaps.</p>
<p>Most of the time, you just need to convert basic C(++) types or the types that you define with your C++ classes. For the former, XS++ comes with a few default mappings for booleans, integers, floating point numbers, and strings. For classes, XS++ can automatically create a mapping of type &quot;O_OBJECT&quot; which uses the de-facto standard way of storing a pointer to the C(++) object in the IV slot of a referenced/blessed scalar. Due to backwards compatibility, this must be explicitly enabled by adding</p>

<pre>    %loadplugin{feature::default_xs_typemap};
</pre>
<p>in <i>typemap.xsp</i> (or near the top of every <i>.xsp</i> file).</p>
<p>If you deal with any other types as arguments or return types, you still need to write both XS and XS++ typemaps for these so that the systems know how to deal with them.</p>
<p>See either &quot;Custom XS typemaps&quot; below for a way to specify XS typemaps from XS++ or perlxs for a discussion of inline XS typemaps that don't require the traditional XS <i>typemap</i> file.</p> <h3>Custom XS typemaps</h3>
<p>XS++ provides a default mapping for object types to an &quot;O_OBJECT&quot; typemap with standard input and output glue code, which should be adequate for most uses.</p>
<p>There are multiple ways to override this default when needed.</p>

<pre>    %typemap{Foo *}{simple}{
        %xs_type{O_MYMAP};
        %xs_input_code{% ... %}; // optional
        %xs_output_code{% ... %}; // optional
    };
</pre>
<p>can be used to define a new type -&gt; XS typemap mapping, with optinal input/output code. Since XS typemap definitions are global, XS input/output code applies to all types with the same %xs_type, hence there is no need to repeat it.</p>

<pre>    %typemap{_}{simple}{
        %name{object};
        %xs_type{O_MYMAP};
        %xs_input_code{% ... %}; // optional
        %xs_output_code{% ... %}; // optional
    };
</pre>
<p>can be used to change the default typemap used for all classes.</p> <h2>DESCRIPTION</h2>
<p>Anything that does not look like a XS++ directive or a class declaration is passed verbatim to XS. If you want XS++ to ignore code that looks like a XS++ directive or class declaration, simply surround it with a raw block delimiter like this:</p>

<pre>  %{
  XS++ won't interpret this
  %}
</pre> <h3>%code</h3>
<p>See under <b>Classes</b>. Note that custom %code blocks are the only exception to the exception handling. By specifying a custom %code block, you forgo the automatic exception handlers.</p> <h3>%file</h3>
<pre>  %file{file/path.h};
  ...
  %file{file/path2};
  ...
  %file{-}
</pre>
<p>By default XS++ output goes to standard output; to change this, use the %file directive; use &quot;-&quot; for standard output.</p> <h3>%module</h3>
<pre>  %module{Module::Name};
</pre>
<p>Will be used to generate the &quot;MODULE=Module::Name&quot; XS directives. It indirectly sets the name of the shared library that is generated as well as the name of the module via which XSLoader will be able to find/load it.</p> <h3>%name</h3>
<pre>  %name{Perl::Class} class MyClass { ... };
  %name{Perl::Func} int foo();
</pre>
<p>Specifies the Perl name under which the C++ class/function will be accessible. By default, constructor names are mapped to &quot;new&quot; in Perl.</p> <h3>%typemap</h3>
<p>See &quot;TYPEMAPS&quot; above.</p> <h3>%length</h3>
<p>When you need to pass a string from Perl to an XSUB that takes the C string and its length as arguments, you may have XS++ pass the length of the string automatically. For example, if you declare a method as follows,</p>

<pre>  void PrintLine( char* line, unsigned int %length{line} );
</pre>
<p>you can call the method from Perl like this:</p>

<pre>  $object-&gt;PrintLine( $string );
</pre>
<p>This feature is also present in plain XS. See also: perlxs.</p>
<p>If you use %length(line) in conjunction with any kind of special code block such as %code, %postcall, etc., then you can refer to the length of the string (here: &quot;line&quot;) <i>efficiently</i> as length(line) in the code.</p> <h3>%alias</h3>
<p>Decorator for function/method declarations such as</p>

<pre>  double add(double a, double b)
    %alias{subtract = 1} %alias{multiply = 2};
</pre>
<p>Which will cause the generation of just a single XSUB using the XS &quot;ALIAS&quot; feature (see perlxs). It will be installed as all of &quot;add&quot;, &quot;subtract&quot;, and &quot;multiply&quot; on the Perl side and call either the C++ &quot;add&quot;, &quot;subtract&quot;, or &quot;multiply&quot; functions depending on which way it was called.</p>
<p>Notes: If used in conjunction with %name{foo} to rename the function, then the %name will only affect the main function name (in the above example, &quot;add&quot; but not &quot;subtract&quot; or &quot;multiply&quot;). When used with the %code feature, the custom code will have to use the &quot;ix&quot; integer variable to decide which function to call. &quot;ix&quot; is set to 0 for the main function. Make sure to read up on the ALIAS feature of plain XS. Aliasing is not supported for constructors and destructors.</p> <h3>Classes</h3>
<pre>  %name{My::Class} class MyClass : public %name{My::Base} MyBase
  {
      // can be called in Perl as My::Class-&gt;new( ... );
      MyClass( int arg );
      // My::Class-&gt;newMyClass( ... );
      %name{newMyClass} MyClass( const char* str, int arg );
  
      // standard DESTROY method
      ~MyClass();
  
      int GetInt();
      void SetValue( int arg = -1 );
  
      %name{SetString} void SetValue( const char* string = NULL );
  
      // Supply a C&lt;CODE:&gt; or C&lt;CLEANUP:&gt; block for the XS
      int MyMethod( int a, int b )
          %code{% RETVAL = a + b; %}
          %cleanup{% /* do something */ %};
  
      // Expose class method as My::ClassMethod::ClassMethod($foo)
      static void ClassMethod( double foo );
      // Expose member variable as a pair of set_boolean/get_boolean accessors
      bool boolean %get %set;
  };
</pre> <h3>Comments</h3>
<p>XS++ recognizes both C-style comments &quot;/* ... */&quot; and C++-style comments &quot;// ...&quot;. Comments are removed from the XS output.</p> <h3>Exceptions</h3>
<p>C++ Exceptions are always caught and transformed to Perl croak() calls. If the exception that was caught inherited from &quot;std::exception&quot;, then the what() message is included in the Perl-level error message. All other exceptions will result in the croak() message &quot;Caught unhandled C++ exception of unknown type&quot;.</p>
<p>Note that if you supply a custom %code block for a function or method, the automatic exception handling is turned off.</p> <h3>Member variables</h3>
<p>By default, member variable declarations are ignored; the %get and %set decorators syntehsize a getter/setter named after the member variable (can be renamed using %name).</p>
<p>XS++ defaults to get_/set_ prefix for getters/setters. This can be overridden on an individual basis by using e.g.</p>

<pre>    int foo %get{readFoo} %set{writeFoo};
</pre>
<p>As an alternative, the class-level %accessors decorator sets the the accessor style for the whole class:</p>

<pre>    %accessors{
        %get_style{no_prefix};
        %set_style{camelcase};
    };
</pre>
<p>Available styles are</p>
<dl> 
<dt>no_prefix =&gt; foo</dt> 
 
<dt>underscore =&gt; get_foo, set_foo</dt> 
 
<dt>camelcase =&gt; getFoo, setFoo</dt> 
 
<dt>uppercase =&gt; GetFoo, SetFoo</dt> 

</dl> <h2>EXAMPLES</h2>
<p>The distribution contains an <i>examples</i> directory. The <i>examples/XSpp-Example</i> directory therein demonstrates a particularly simple way of getting started with XS++.</p> <h2>AUTHOR</h2>
<p>Mattia Barbon &lt;mbarbon@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

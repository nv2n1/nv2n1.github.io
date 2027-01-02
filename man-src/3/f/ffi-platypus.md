---
title: "FFI::Platypus(3)"
name: "ffi-platypus"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus/"
description: "FFI::Platypus – Write Perl bindings to non-Perl libraries with FFI. No XS required."
---

<p>FFI::Platypus – Write Perl bindings to non-Perl libraries with FFI. No XS required.</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::Platypus 2.00;
 
 # for all new code you should use api =&gt; 2
 my $ffi = FFI::Platypus-&gt;new(
   api =&gt; 2,
   lib =&gt; undef, # search libc
 );
 
 # call dynamically
 $ffi-&gt;function( puts =&gt; ['string'] =&gt; 'int' )-&gt;call("hello world");
 
 # attach as a xsub and call (much faster)
 $ffi-&gt;attach( puts =&gt; ['string'] =&gt; 'int' );
 puts("hello world");</code></pre><h2>DESCRIPTION</h2>
<p>Platypus is a library for creating interfaces to machine code libraries written in languages like C, C++, Go, Fortran, Rust, Pascal. Essentially anything that gets compiled into machine code. This implementation uses libffi &lt;https://sourceware.org/libffi/&gt; to accomplish this task. libffi &lt;https://sourceware.org/libffi/&gt; is battle tested by a number of other scripting and virtual machine languages, such as Python and Ruby to serve a similar role. There are a number of reasons why you might want to write an extension with Platypus instead of XS:</p>
<dl> 
<dt>FFI / Platypus does not require messing with the guts of Perl</dt> 
<dd>XS is less of an API and more of the guts of perl splayed out to do whatever you want. That may at times be very powerful, but it can also be a frustrating exercise in hair pulling.</dd> 
<dt>FFI / Platypus is portable</dt> 
<dd>Lots of languages have FFI interfaces, and it is subjectively easier to port an extension written in FFI in Perl or another language to FFI in another language or Perl. One goal of the Platypus Project is to reduce common interface specifications to a common format like JSON that could be shared between different languages.</dd> 
<dt>FFI / Platypus could be a bridge to Raku</dt> 
<dd>One of those &quot;other&quot; languages could be Raku and Raku already has an FFI interface I am told.</dd> 
<dt>FFI / Platypus can be reimplemented</dt> 
<dd>In a bright future with multiple implementations of Perl 5, each interpreter will have its own implementation of Platypus, allowing extensions to be written once and used on multiple platforms, in much the same way that Ruby-FFI extensions can be use in Ruby, JRuby and Rubinius.</dd> 
<dt>FFI / Platypus is pure perl (sorta)</dt> 
<dd>One Platypus script or module works on any platform where the libraries it uses are available. That means you can deploy your Platypus script in a shared filesystem where they may be run on different platforms. It also means that Platypus modules do not need to be installed in the platform specific Perl library path.</dd> 
<dt>FFI / Platypus is not C or C++ centric</dt> 
<dd>XS is implemented primarily as a bunch of C macros, which requires at least some understanding of C, the C pre-processor, and some C++ caveats (since on some platforms Perl is compiled and linked with a C++ compiler). Platypus on the other hand could be used to call other compiled languages, like Fortran, Go, Rust, Pascal, C++, or even assembly, allowing you to focus on your strengths.</dd> 
<dt>FFI / Platypus does not require a parser</dt> 
<dd>Inline isolates the extension developer from XS to some extent, but it also requires a parser. The various Inline language bindings are a great technical achievement, but I think writing a parser for every language that you want to interface with is a bit of an anti-pattern.</dd>
</dl>
<p>This document consists of an API reference, a set of examples, some support and development (for contributors) information. If you are new to Platypus or FFI, you may want to skip down to the EXAMPLES to get a taste of what you can do with Platypus.</p>
<p>Platypus has extensive documentation of types at FFI::Platypus::Type and its custom types API at FFI::Platypus::API.</p>
<p>You are <b>strongly</b> encouraged to use API level 2 for all new code. There are a number of improvements and design fixes that you get for free. You should even consider updating existing modules to use API level 2 where feasible. How do I do that you might ask? Simply pass in the API level to the platypus constructor.</p>

<pre> my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
</pre>
<p>The Platypus documentation has already been updated to assume API level 1.</p> <h2>CONSTRUCTORS</h2> <h3>new</h3>
<pre> my $ffi = FFI::Platypus-&gt;new( api =&gt; 2, %options);
</pre>
<p>Create a new instance of FFI::Platypus.</p>
<p>Any types defined with this instance will be valid for this instance only, so you do not need to worry about stepping on the toes of other CPAN FFI / Platypus Authors.</p>
<p>Any functions found will be out of the list of libraries specified with the lib attribute.</p>
<p><i>options</i></p>
<dl> 
<dt>api</dt> 
<dd>[version 0.91] <p>Sets the API level. The recommended value for all new code is 2. The Platypus documentation assumes API level 2 except for a few places that specifically document older versions. You should only use a lower value for a legacy code base that cannot be migrated to a newer API level. Legal values are:</p> </dd>
</dl> <dl> 
<dt>0</dt> 
<dd>Original API level. See FFI::Platypus::TypeParser::Version0 for details on the differences.</dd> 
<dt>1</dt> 
<dd>Enable version 1 API type parser which allows pass-by-value records and type decoration on basic types.</dd> 
<dt>2</dt> 
<dd>Enable version 2 API. The Platypus documentation assumes this api level is set. <p>API version 2 is identical to version 1, except:</p> </dd>
</dl> <dl> 
<dt>Pointer functions that return &quot;NULL&quot; will return &quot;undef&quot; instead of empty list</dt> 
<dd>This fixes a long standing design bug in Platypus.</dd> 
<dt>Array references may be passed to pointer argument types</dt> 
<dd>This replicates the behavior of array argument types with no size. So the types &quot;sint8*&quot; and &quot;sint8[]&quot; behave identically when an array reference is passed in. They differ in that, as before, you can pass a scalar reference into type &quot;sint8*&quot;.</dd> 
<dt>The fixed string type can be specified without pointer modifier</dt> 
<dd>That is you can use string(10) instead of &quot;string(10)*&quot; as you were previously able to in API 0.</dd>
</dl>  
<dl> 
<dt>lib</dt> 
<dd>Either a pathname (string) or a list of pathnames (array ref of strings) to pre-populate the lib attribute. Use &quot;[undef]&quot; to search the current process for symbols. <p>0.48</p> <p>&quot;undef&quot; (without the array reference) can be used to search the current process for symbols.</p> </dd> 
<dt>ignore_not_found</dt> 
<dd>[version 0.15] <p>Set the ignore_not_found attribute.</p> </dd> 
<dt>lang</dt> 
<dd>[version 0.18] <p>Set the lang attribute.</p> </dd>
</dl> <h2>ATTRIBUTES</h2> <h3>lib</h3>
<pre> $ffi-&gt;lib($path1, $path2, ...);
 my @paths = $ffi-&gt;lib;
</pre>
<p>The list of libraries to search for symbols in.</p>
<p>The most portable and reliable way to find dynamic libraries is by using FFI::CheckLib, like this:</p>

<pre> use FFI::CheckLib 0.06;
 $ffi-&gt;lib(find_lib_or_die lib =&gt; 'archive');
   # finds libarchive.so on Linux
   #       libarchive.bundle on OS X
   #       libarchive.dll (or archive.dll) on Windows
   #       cygarchive-13.dll on Cygwin
   #       ...
   # and will die if it isn't found
</pre>
<p>FFI::CheckLib has a number of options, such as checking for specific symbols, etc. You should consult the documentation for that module.</p>
<p>As a special case, if you add &quot;undef&quot; as a &quot;library&quot; to be searched, Platypus will also search the current process for symbols. This is mostly useful for finding functions in the standard C library, without having to know the name of the standard c library for your platform (as it turns out it is different just about everywhere!).</p>
<p>You may also use the &quot;find_lib&quot; method as a shortcut:</p>

<pre> $ffi-&gt;find_lib( lib =&gt; 'archive' );
</pre> <h3>ignore_not_found</h3>
<p>[version 0.15]</p>

<pre> $ffi-&gt;ignore_not_found(1);
 my $ignore_not_found = $ffi-&gt;ignore_not_found;
</pre>
<p>Normally the attach and function methods will throw an exception if it cannot find the name of the function you provide it. This will change the behavior such that function will return &quot;undef&quot; when the function is not found and attach will ignore functions that are not found. This is useful when you are writing bindings to a library and have many optional functions and you do not wish to wrap every call to function or attach in an &quot;eval&quot;.</p> <h3>lang</h3>
<p>[version 0.18]</p>

<pre> $ffi-&gt;lang($language);
</pre>
<p>Specifies the foreign language that you will be interfacing with. The default is C. The foreign language specified with this attribute changes the default native types (for example, if you specify Rust, you will get &quot;i32&quot; as an alias for &quot;sint32&quot; instead of &quot;int&quot; as you do with C).</p>
<p>If the foreign language plugin supports it, this will also enable Platypus to find symbols using the demangled names (for example, if you specify CPP for C++ you can use method names like Foo::get_bar() with &quot;attach&quot; or &quot;function&quot;.</p> <h3>api</h3>
<p>[version 1.11]</p>

<pre> my $level = $ffi-&gt;api;
</pre>
<p>Returns the API level of the Platypus instance.</p> <h2>METHODS</h2> <h3>type</h3>
<pre> $ffi-&gt;type($typename);
 $ffi-&gt;type($typename =&gt; $alias);
</pre>
<p>Define a type. The first argument is the native or C name of the type. The second argument (optional) is an alias name that you can use to refer to this new type. See FFI::Platypus::Type for legal type definitions.</p>
<p>Examples:</p>

<pre> $ffi-&gt;type('sint32');            # only checks to see that sint32 is a valid type
 $ffi-&gt;type('sint32' =&gt; 'myint'); # creates an alias myint for sint32
 $ffi-&gt;type('bogus');             # dies with appropriate diagnostic
</pre> <h3>custom_type</h3>
<pre> $ffi-&gt;custom_type($alias =&gt; {
   native_type         =&gt; $native_type,
   native_to_perl      =&gt; $coderef,
   perl_to_native      =&gt; $coderef,
   perl_to_native_post =&gt; $coderef,
 });
</pre>
<p>Define a custom type. See FFI::Platypus::Type#Custom-Types for details.</p> <h3>load_custom_type</h3>
<pre> $ffi-&gt;load_custom_type($name =&gt; $alias, @type_args);
</pre>
<p>Load the custom type defined in the module <i>$name</i><i></i>, and make an alias <i></i><i>$alias</i><i></i>. If the custom type requires any arguments, they may be passed in as <i></i><i>@type_args</i><i></i>. See FFI::Platypus::Type#Custom-Types for details.</p>
<p>If <i>$name</i><i></i> contains &quot;::&quot; then it will be assumed to be a fully qualified package name. If not, then &quot;FFI::Platypus::Type::&quot; will be prepended to it.</p> <h3>types</h3>
<pre> my @types = $ffi-&gt;types;
 my @types = FFI::Platypus-&gt;types;
</pre>
<p>Returns the list of types that FFI knows about. This will include the native &quot;libffi&quot; types (example: &quot;sint32&quot;, &quot;opaque&quot; and &quot;double&quot;) and the normal C types (example: &quot;unsigned int&quot;, &quot;uint32_t&quot;), any types that you have defined using the type method, and custom types.</p>
<p>The list of types that Platypus knows about varies somewhat from platform to platform, FFI::Platypus::Type includes a list of the core types that you can always count on having access to.</p>
<p>It can also be called as a class method, in which case, no user defined or custom types will be included in the list.</p> <h3>type_meta</h3>
<pre> my $meta = $ffi-&gt;type_meta($type_name);
 my $meta = FFI::Platypus-&gt;type_meta($type_name);
</pre>
<p>Returns a hash reference with the meta information for the given type.</p>
<p>It can also be called as a class method, in which case, you won't be able to get meta data on user defined types.</p>
<p>The format of the meta data is implementation dependent and subject to change. It may be useful for display or debugging.</p>
<p>Examples:</p>

<pre> my $meta = $ffi-&gt;type_meta('int');        # standard int type
 my $meta = $ffi-&gt;type_meta('int[64]');    # array of 64 ints
 $ffi-&gt;type('int[128]' =&gt; 'myintarray');
 my $meta = $ffi-&gt;type_meta('myintarray'); # array of 128 ints
</pre> <h3>mangler</h3>
<pre> $ffi-&gt;mangler(\&amp;mangler);
</pre>
<p>Specify a customer mangler to be used for symbol lookup. This is usually useful when you are writing bindings for a library where all of the functions have the same prefix. Example:</p>

<pre> $ffi-&gt;mangler(sub {
   my($symbol) = @_;
   return &quot;foo_$symbol&quot;;
 });
 
 $ffi-&gt;function( get_bar =&gt; [] =&gt; 'int' );  # attaches foo_get_bar
 
 my $f = $ffi-&gt;function( set_baz =&gt; ['int'] =&gt; 'void' );
 $f-&gt;call(22); # calls foo_set_baz
</pre> <h3>function</h3>
<pre> my $function = $ffi-&gt;function($name =&gt; \@argument_types =&gt; $return_type);
 my $function = $ffi-&gt;function($address =&gt; \@argument_types =&gt; $return_type);
 my $function = $ffi-&gt;function($name =&gt; \@argument_types =&gt; $return_type, \&amp;wrapper);
 my $function = $ffi-&gt;function($address =&gt; \@argument_types =&gt; $return_type, \&amp;wrapper);
</pre>
<p>Returns an object that is similar to a code reference in that it can be called like one.</p>
<p>Caveat: many situations require a real code reference, so at the price of a performance penalty you can get one like this:</p>

<pre> my $function = $ffi-&gt;function(...);
 my $coderef = sub { $function-&gt;(@_) };
</pre>
<p>It may be better, and faster to create a real Perl function using the attach method.</p>
<p>In addition to looking up a function by name you can provide the address of the symbol yourself:</p>

<pre> my $address = $ffi-&gt;find_symbol('my_function');
 my $function = $ffi-&gt;function($address =&gt; ...);
</pre>
<p>Under the covers, function uses find_symbol when you provide it with a name, but it is useful to keep this in mind as there are alternative ways of obtaining a functions address. Example: a C function could return the address of another C function that you might want to call.</p>
<p>[version 0.76]</p>
<p>If the last argument is a code reference, then it will be used as a wrapper around the function when called. The first argument to the wrapper will be the inner function, or if it is later attached an xsub. This can be used if you need to verify/modify input/output data.</p>
<p>Examples:</p>

<pre> my $function = $ffi-&gt;function('my_function_name', ['int', 'string'] =&gt; 'string');
 my $return_string = $function-&gt;(1, &quot;hi there&quot;);
</pre>
<p>[version 0.91]</p>

<pre> my $function = $ffi-&gt;function( $name =&gt; \@fixed_argument_types =&gt; \@var_argument_types =&gt; $return_type);
 my $function = $ffi-&gt;function( $name =&gt; \@fixed_argument_types =&gt; \@var_argument_types =&gt; $return_type, \&amp;wrapper);
 my $function = $ffi-&gt;function( $name =&gt; \@fixed_argument_types =&gt; \@var_argument_types);
 my $function = $ffi-&gt;function( $name =&gt; \@fixed_argument_types =&gt; \@var_argument_types =&gt; \&amp;wrapper);
</pre>
<p>Version 0.91 and later allows you to creat functions for c variadic functions (such as printf, scanf, etc) which can take a variable number of arguments. The first set of arguments are the fixed set, the second set are the variable arguments to bind with. The variable argument types must be specified in order to create a function object, so if you need to call variadic function with different set of arguments then you will need to create a new function object each time:</p>

<pre> # int printf(const char *fmt, ...);
 $ffi-&gt;function( printf =&gt; ['string'] =&gt; ['int'] =&gt; 'int' )
     -&gt;call(&quot;print integer %d\n&quot;, 42);
 $ffi-&gt;function( printf =&gt; ['string'] =&gt; ['string'] =&gt; 'int' )
     -&gt;call(&quot;print string %s\n&quot;, 'platypus');
</pre>
<p>Some older versions of libffi and possibly some platforms may not support variadic functions. If you try to create a one, then an exception will be thrown.</p>
<p>[version 1.26]</p>
<p>If the return type is omitted then &quot;void&quot; will be the assumed return type.</p> <h3>attach</h3>
<pre> $ffi-&gt;attach($name =&gt; \@argument_types =&gt; $return_type);
 $ffi-&gt;attach([$c_name =&gt; $perl_name] =&gt; \@argument_types =&gt; $return_type);
 $ffi-&gt;attach([$address =&gt; $perl_name] =&gt; \@argument_types =&gt; $return_type);
 $ffi-&gt;attach($name =&gt; \@argument_types =&gt; $return_type, \&amp;wrapper);
 $ffi-&gt;attach([$c_name =&gt; $perl_name] =&gt; \@argument_types =&gt; $return_type, \&amp;wrapper);
 $ffi-&gt;attach([$address =&gt; $perl_name] =&gt; \@argument_types =&gt; $return_type, \&amp;wrapper);
</pre>
<p>Find and attach a C function as a real live Perl xsub. The advantage of attaching a function over using the function method is that it is much much much faster since no object resolution needs to be done. The disadvantage is that it locks the function and the FFI::Platypus instance into memory permanently, since there is no way to deallocate an xsub.</p>
<p>If just one <i>$name</i><i></i> is given, then the function will be attached in Perl with the same name as it has in C. The second form allows you to give the Perl function a different name. You can also provide an address (the third form), just like with the function method.</p>
<p>Examples:</p>

<pre> $ffi-&gt;attach('my_function_name', ['int', 'string'] =&gt; 'string');
 $ffi-&gt;attach(['my_c_function_name' =&gt; 'my_perl_function_name'], ['int', 'string'] =&gt; 'string');
 my $string1 = my_function_name($int);
 my $string2 = my_perl_function_name($int);
</pre>
<p>[version 0.20]</p>
<p>If the last argument is a code reference, then it will be used as a wrapper around the attached xsub. The first argument to the wrapper will be the inner xsub. This can be used if you need to verify/modify input/output data.</p>
<p>Examples:</p>

<pre> $ffi-&gt;attach('my_function', ['int', 'string'] =&gt; 'string', sub {
   my($my_function_xsub, $integer, $string) = @_;
   $integer++;
   $string .= &quot; and another thing&quot;;
   my $return_string = $my_function_xsub-&gt;($integer, $string);
   $return_string =~ s/Belgium//; # HHGG remove profanity
   $return_string;
 });
</pre>
<p>[version 0.91]</p>

<pre> $ffi-&gt;attach($name =&gt; \@fixed_argument_types =&gt; \@var_argument_types, $return_type);
 $ffi-&gt;attach($name =&gt; \@fixed_argument_types =&gt; \@var_argument_types, $return_type, \&amp;wrapper);
</pre>
<p>As of version 0.91 you can attach a variadic functions, if it is supported by the platform / libffi that you are using. For details see the &quot;function&quot; documentation. If not supported by the implementation then an exception will be thrown.</p> <h3>closure</h3>
<pre> my $closure = $ffi-&gt;closure($coderef);
 my $closure = FFI::Platypus-&gt;closure($coderef);
</pre>
<p>Prepares a code reference so that it can be used as a FFI closure (a Perl subroutine that can be called from C code). For details on closures, see FFI::Platypus::Type#Closures and FFI::Platypus::Closure.</p> <h3>cast</h3>
<pre> my $converted_value = $ffi-&gt;cast($original_type, $converted_type, $original_value);
</pre>
<p>The &quot;cast&quot; function converts an existing <i>$original_value</i><i></i> of type <i></i><i>$original_type</i><i></i> into one of type <i></i><i>$converted_type</i><i></i>. Not all types are supported, so care must be taken. For example, to get the address of a string, you can do this:</p>

<pre> my $address = $ffi-&gt;cast('string' =&gt; 'opaque', $string_value);
</pre>
<p>Something that won't work is trying to cast an array to anything:</p>

<pre> my $address = $ffi-&gt;cast('int[10]' =&gt; 'opaque', \@list);  # WRONG
</pre> <h3>attach_cast</h3>
<pre> $ffi-&gt;attach_cast(&quot;cast_name&quot;, $original_type, $converted_type);
 $ffi-&gt;attach_cast(&quot;cast_name&quot;, $original_type, $converted_type, \&amp;wrapper);
 my $converted_value = cast_name($original_value);
</pre>
<p>This function attaches a cast as a permanent xsub. This will make it faster and may be useful if you are calling a particular cast a lot.</p>
<p>[version 1.26]</p>
<p>A wrapper may be added as the last argument to &quot;attach_cast&quot; and works just like the wrapper for &quot;attach&quot; and &quot;function&quot; methods.</p> <h3>sizeof</h3>
<pre> my $size = $ffi-&gt;sizeof($type);
 my $size = FFI::Platypus-&gt;sizeof($type);
</pre>
<p>Returns the total size of the given type in bytes. For example to get the size of an integer:</p>

<pre> my $intsize = $ffi-&gt;sizeof('int');   # usually 4
 my $longsize = $ffi-&gt;sizeof('long'); # usually 4 or 8 depending on platform
</pre>
<p>You can also get the size of arrays</p>

<pre> my $intarraysize = $ffi-&gt;sizeof('int[64]');  # usually 4*64
 my $intarraysize = $ffi-&gt;sizeof('long[64]'); # usually 4*64 or 8*64
                                              # depending on platform
</pre>
<p>Keep in mind that &quot;pointer&quot; types will always be the pointer / word size for the platform that you are using. This includes strings, opaque and pointers to other types.</p>
<p>This function is not very fast, so you might want to save this value as a constant, particularly if you need the size in a loop with many iterations.</p> <h3>alignof</h3>
<p>[version 0.21]</p>

<pre> my $align = $ffi-&gt;alignof($type);
</pre>
<p>Returns the alignment of the given type in bytes.</p> <h3>kindof</h3>
<p>[version 1.24]</p>

<pre> my $kind = $ffi-&gt;kindof($type);
</pre>
<p>Returns the kind of a type. This is a string with a value of one of</p>
<dl> 
<dt>&quot;void&quot;</dt> 
 
<dt>&quot;scalar&quot;</dt> 
 
<dt>&quot;string&quot;</dt> 
 
<dt>&quot;closure&quot;</dt> 
 
<dt>&quot;record&quot;</dt> 
 
<dt>&quot;record-value&quot;</dt> 
 
<dt>&quot;pointer&quot;</dt> 
 
<dt>&quot;array&quot;</dt> 
 
<dt>&quot;object&quot;</dt> 

</dl> <h3>countof</h3>
<p>[version 1.24]</p>

<pre> my $count = $ffi-&gt;countof($type);
</pre>
<p>For array types returns the number of elements in the array (returns 0 for variable length array). For the &quot;void&quot; type returns 0. Returns 1 for all other types.</p> <h3>def</h3>
<p>[version 1.24]</p>

<pre> $ffi-&gt;def($package, $type, $value);
 my $value = $ff-&gt;def($package, $type);
</pre>
<p>This method allows you to store data for types. If the $package is not provided, then the caller's package will be used. $type must be a legal Platypus type for the FFI::Platypus instance.</p> <h3>unitof</h3>
<p>[version 1.24]</p>

<pre> my $unittype = $ffi-&gt;unitof($type);
</pre>
<p>For array and pointer types, returns the basic type without the array or pointer part. In other words, for &quot;sin16[]&quot; or &quot;sint16*&quot; it will return &quot;sint16&quot;.</p> <h3>find_lib</h3>
<p>[version 0.20]</p>

<pre> $ffi-&gt;find_lib( lib =&gt; $libname );
</pre>
<p>This is just a shortcut for calling FFI::CheckLib#find_lib and updating the &quot;lib&quot; attribute appropriately. Care should be taken though, as this method simply passes its arguments to FFI::CheckLib#find_lib, so if your module or script is depending on a specific feature in FFI::CheckLib then make sure that you update your prerequisites appropriately.</p> <h3>find_symbol</h3>
<pre> my $address = $ffi-&gt;find_symbol($name);
</pre>
<p>Return the address of the given symbol (usually function).</p> <h3>bundle</h3>
<p>[version 0.96 api = 1+]</p>

<pre> $ffi-&gt;bundle($package, \@args);
 $ffi-&gt;bundle(\@args);
 $ffi-&gt;bundle($package);
 $ffi-&gt;bundle;
</pre>
<p>This is an interface for bundling compiled code with your distribution intended to eventually replace the &quot;package&quot; method documented above. See FFI::Platypus::Bundle for details on how this works.</p> <h3>package</h3>
<p>[version 0.15 api = 0]</p>

<pre> $ffi-&gt;package($package, $file); # usually __PACKAGE__ and __FILE__ can be used
 $ffi-&gt;package;                  # autodetect
</pre>
<p><b>Note</b>: This method is officially discouraged in favor of &quot;bundle&quot; described above.</p>
<p>If you use FFI::Build (or the older deprecated Module::Build::FFI to bundle C code with your distribution, you can use this method to tell the FFI::Platypus instance to look for symbols that came with the dynamic library that was built when your distribution was installed.</p> <h3>abis</h3>
<pre> my $href = $ffi-&gt;abis;
 my $href = FFI::Platypus-&gt;abis;
</pre>
<p>Get the legal ABIs supported by your platform and underlying implementation. What is supported can vary a lot by CPU and by platform, or even between 32 and 64 bit on the same CPU and platform. They keys are the &quot;ABI&quot; names, also known as &quot;calling conventions&quot;. The values are integers used internally by the implementation to represent those ABIs.</p> <h3>abi</h3>
<pre> $ffi-&gt;abi($name);
</pre>
<p>Set the ABI or calling convention for use in subsequent calls to &quot;function&quot; or &quot;attach&quot;. May be either a string name or integer value from the &quot;abis&quot; method above.</p> <h2>EXAMPLES</h2>
<p>Here are some examples. These examples are provided in full with the Platypus distribution in the &quot;examples&quot; directory. There are also some more examples in FFI::Platypus::Type that are related to types.</p> <h3>Passing and Returning Integers</h3>
<p><i>C Source</i></p>

<pre> int add(int a, int b) {
   return a+b;
 }
</pre>
<p><i>Perl Source</i></p>

<pre> use FFI::Platypus 2.00;
 use FFI::CheckLib qw( find_lib_or_die );
 use File::Basename qw( dirname );
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2, lib =&gt; './add.so' );
 $ffi-&gt;attach( add =&gt; ['int', 'int'] =&gt; 'int' );
 
 print add(1,2), &quot;\n&quot;;  # prints 3
</pre>
<p><i>Execute</i></p>

<pre> $ cc -shared -o add.so add.c
 $ perl add.pl
 3
</pre>
<p><i>Discussion</i></p>
<p>Basic types like integers and floating points are the easiest to pass across the FFI boundary. Because they are values that are passed on the stack (or through registers) you don't need to worry about memory allocations or ownership.</p>
<p>Here we are building our own C dynamic library using the native C compiler on a Unix like platform. The exact incantation that you will use to do this would unfortunately depend on your platform and C compiler.</p>
<p>By default, Platypus uses the Platypus C language plugin, which gives you easy access to many of the basic types used by C APIs. (for example &quot;int&quot;, &quot;unsigned long&quot;, &quot;double&quot;, &quot;size_t&quot; and others).</p>
<p>If you are working with another language like Fortran, Go, Rust or Zig, you will find similar examples where you can use the Platypus language plugin for that language and use the native types.</p> <h3>String Arguments (with puts)</h3>
<p><i>C API</i></p>
<p>cppreference - puts &lt;https://en.cppreference.com/w/c/io/puts&gt;</p>
<p><i>Perl Source</i></p>

<pre> use FFI::Platypus 2.00;
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2, lib =&gt; undef );
 $ffi-&gt;attach( puts =&gt; ['string'] =&gt; 'int' );
 
 puts(&quot;hello world&quot;);
</pre>
<p><i>Execute</i></p>

<pre> $ perl puts.pl
 hello world
</pre>
<p><i>Discussion</i></p>
<p>Passing strings into a C function as an argument is also pretty easy using Platypus. Just use the &quot;string&quot; type, which is equivalent to the C &lt;char *&gt; or &quot;const char *&quot; types.</p>
<p>In this example we are using the C Standard Library's &quot;puts&quot; function, so we don't need to build our own C code. We do still need to tell Platypus where to look for the &quot;puts&quot; symbol though, which is why we set &quot;lib&quot; to &quot;undef&quot;. This is a special value which tells Platypus to search the Perl runtime executable itself (including any dynamic libraries) for symbols. That helpfully includes the C Standard Library.</p> <h3>Returning Strings</h3>
<p><i>C Source</i></p>

<pre> #include &lt;string.h&gt;
 #include &lt;stdlib.h&gt;
 
 const char *
 string_reverse(const char *input)
 {
   static char *output = NULL;
   int i, len;
 
   if(output != NULL)
     free(output);
 
   if(input == NULL)
     return NULL;
 
   len = strlen(input);
   output = malloc(len+1);
 
   for(i=0; input[i]; i++)
     output[len-i-1] = input[i];
   output[len] = '\0';
 
   return output;
 }
</pre>
<p><i>Perl Source</i></p>

<pre> use FFI::Platypus 2.00;
 
 my $ffi = FFI::Platypus-&gt;new(
   api =&gt; 2,
   lib =&gt; './string_reverse.so',
 );
 
 $ffi-&gt;attach( string_reverse =&gt; ['string'] =&gt; 'string' );
 
 print string_reverse(&quot;\nHello world&quot;);
 
 string_reverse(undef);
</pre>
<p><i>Execute</i></p>

<pre> $ cc -shared -o string_reverse.so string_reverse.c
 $ perl string_reverse.pl
 dlrow olleH
</pre>
<p><i>Discussion</i></p>
<p>The C code here takes an input ASCII string and reverses it, returning the result. Note that it retains ownership of the string, the caller is expected to use it before the next call to &quot;reverse_string&quot;, or copy it.</p>
<p>The Perl code simply declares the return value as &quot;string&quot; and is very simple. This does bring up an inconsistency though, strings passed in to a function as arguments are passed by reference, whereas the return value is copied! This is usually what you want because C APIs usually follow this pattern where you are expected to make your own copy of the string.</p>
<p>At the end of the program we call &quot;reverse_string&quot; with &quot;undef&quot;, which gets translated to C as &quot;NULL&quot;. This allows it to free the output buffer so that the memory will not leak.</p> <h3>Returning and Freeing Strings with Embedded NULLs</h3>
<p><i>C Source</i></p>

<pre> #include &lt;string.h&gt;
 #include &lt;stdlib.h&gt;
 
 char *
 string_crypt(const char *input, int len, const char *key)
 {
   char *output;
   int i, n;
 
   if(input == NULL)
     return NULL;
 
   output = malloc(len+1);
   output[len] = '\0';
 
   for(i=0, n=0; i&lt;len; i++, n++) {
     if(key[n] == '\0')
       n = 0;
     output[i] = input[i] ^ key[n];
   }
 
   return output;
 }
 
 void
 string_crypt_free(char *output)
 {
   if(output != NULL)
     free(output);
 }
</pre>
<p><i>Perl Source</i></p>

<pre> use FFI::Platypus 2.00;
 use FFI::Platypus::Buffer qw( buffer_to_scalar );
 use YAML ();
 
 my $ffi = FFI::Platypus-&gt;new(
   api =&gt; 2,
   lib =&gt; './xor_cipher.so',
 );
 
 $ffi-&gt;attach( string_crypt_free =&gt; ['opaque'] );
 
 $ffi-&gt;attach( string_crypt =&gt; ['string','int','string'] =&gt; 'opaque' =&gt; sub{
   my($xsub, $input, $key) = @_;
   my $ptr = $xsub-&gt;($input, length($input), $key);
   my $output = buffer_to_scalar $ptr, length($input);
   string_crypt_free($ptr);
   return $output;
 });
 
 my $orig = &quot;hello world&quot;;
 my $key  = &quot;foobar&quot;;
 
 print YAML::Dump($orig);
 my $encrypted = string_crypt($orig, $key);
 print YAML::Dump($encrypted);
 my $decrypted = string_crypt($encrypted, $key);
 print YAML::Dump($decrypted);
</pre>
<p><i>Execute</i></p>

<pre> $ cc -shared -o xor_cipher.so xor_cipher.c
 $ perl xor_cipher.pl
 --- hello world
 --- &quot;\x0e\n\x03\x0e\x0eR\x11\0\x1d\x0e\x05&quot;
 --- hello world
</pre>
<p><i>Discussion</i></p>
<p>The C code here also returns a string, but it has some different expectations, so we can't just use the &quot;string&quot; type like we did in the previous example and copy the string.</p>
<p>This C code implements a simple XOR cipher. Given an input string and a key it returns an encrypted or decrypted output string where the characters are XORd with the key. There are some challenges here though. First the input and output strings can have embedded &quot;NULL&quot;s in them. For the string passed in, we can provide the length of the input string. For the output, the &quot;string&quot; type expects a &quot;NULL&quot; terminated string, so we can't use that. So instead we get a pointer to the output using the &quot;opaque&quot; type. Because we know that the output string is the same length as the input string we can convert the pointer to a regular Perl string using the &quot;buffer_to_scalar&quot; function. (For more details about working with buffers and strings see FFI::Platypus::Buffer).</p>
<p>Next, the C code here does not keep the pointer to the output string, as in the previous example. We are expected to call &quot;string_encrypt_free&quot; when we are done. Since we are getting the pointer back from the C code instead of copying the string that is easy to do.</p>
<p>Finally, we are using a wrapper to hide a lot of this complexity from our caller. The last argument to the &quot;attach&quot; call is a code reference which will wrap around the C function, which is passed in as the first argument of the wrapper. This is a good practice when writing modules, to hide the complexity of C.</p> <h3>Pointers</h3>
<p><i>C Source</i></p>

<pre> void
 swap(int *a, int *b)
 {
   int tmp = *b;
   *b = *a;
   *a = tmp;
 }
</pre>
<p><i>Perl Source</i></p>

<pre> use FFI::Platypus 2.00;
 
 my $ffi = FFI::Platypus-&gt;new(
   api =&gt; 2,
   lib =&gt; './swap.so',
 );
 
 $ffi-&gt;attach( swap =&gt; ['int*','int*'] );
 
 my $a = 1;
 my $b = 2;
 
 print &quot;[a,b] = [$a,$b]\n&quot;;
 
 swap( \$a, \$b );
 
 print &quot;[a,b] = [$a,$b]\n&quot;;
</pre>
<p><i>Execute</i></p>

<pre> $ cc -shared -o swap.so swap.c
 $ perl swap.pl
 [a,b] = [1,2]
 [a,b] = [2,1]
</pre>
<p><i>Discussion</i></p>
<p>Pointers are often use in C APIs to return simple values like this. Platypus provides access to pointers to primitive types by appending &quot;*&quot; to the primitive type. Here for example we are using &quot;int*&quot; to create a function that takes two pointers to integers and swaps their values.</p>
<p>When calling the function from Perl we pass in a reference to a scalar. Strictly speaking Perl allows modifying the argument values to subroutines, so we could have allowed just passing in a scalar, but in the design of Platypus we decided that forcing the use of a reference here emphasizes that you are passing a reference to the variable, not just the value.</p>
<p>Not pictured in this example, but you can also pass in &quot;undef&quot; for a pointer value and that will be translated into &quot;NULL&quot; on the C side. You can also return a pointer to a primitive type from a function, again this will be returned to Perl as a reference to a scalar. Platypus also supports string pointers (&quot;string*&quot;). (Though the C equivalent to a &quot;string*&quot; is a double pointer to char &quot;char**&quot;).</p> <h3>Opaque Pointers (objects)</h3>
<p><i>C Source</i></p>

<pre> #include &lt;string.h&gt;
 #include &lt;stdlib.h&gt;
 
 typedef struct person_t {
   char *name;
   unsigned int age;
 } person_t;
 
 person_t *
 person_new(const char *name, unsigned int age) {
   person_t *self = malloc(sizeof(person_t));
   self-&gt;name = strdup(name);
   self-&gt;age  = age;
 }
 
 const char *
 person_name(person_t *self) {
   return self-&gt;name;
 }
 
 unsigned int
 person_age(person_t *self) {
   return self-&gt;age;
 }
 
 void
 person_free(person_t *self) {
   free(self-&gt;name);
   free(self);
 }
</pre>
<p><i>Perl Source</i></p>

<pre> use FFI::Platypus 2.00;
 
 my $ffi = FFI::Platypus-&gt;new(
   api =&gt; 2,
   lib =&gt; './person.so',
 );
 
 $ffi-&gt;type( 'opaque' =&gt; 'person_t' );
 
 $ffi-&gt;attach( person_new =&gt;  ['string','unsigned int'] =&gt; 'person_t'       );
 $ffi-&gt;attach( person_name =&gt; ['person_t']              =&gt; 'string'       );
 $ffi-&gt;attach( person_age =&gt;  ['person_t']              =&gt; 'unsigned int' );
 $ffi-&gt;attach( person_free =&gt; ['person_t']                                  );
 
 my $person = person_new( 'Roger Frooble Bits', 35 );
 
 print &quot;name = &quot;, person_name($person), &quot;\n&quot;;
 print &quot;age  = &quot;, person_age($person),  &quot;\n&quot;;
 
 person_free($person);
</pre>
<p><i>Execute</i></p>

<pre> $ cc -shared -o person.so person.c
 $ perl person.pl
 name = Roger Frooble Bits
 age  = 35
</pre>
<p><i>Discussion</i></p>
<p>An opaque pointer is a pointer (memory address) that is pointing to <i>something</i> but you do not know the structure of that something. In C this is usually a &quot;void*&quot;, but it could also be a pointer to a &quot;struct&quot; without a defined body.</p>
<p>This is often used to as an abstraction around objects in C. Here in the C code we have a &quot;person_t&quot; struct with functions to create (a constructor), free (a destructor) and query it (methods).</p>
<p>The Perl code can then use the constructor, methods and destructors without having to understand the internals. The &quot;person_t&quot; internals can also be changed without having to modify the calling code.</p>
<p>We use the Platypus type method to create an alias of &quot;opaque&quot; called &quot;person_t&quot;. While this is not necessary, it does make the Perl code easier to understand.</p>
<p>In later examples we will see how to hide the use of &quot;opaque&quot; types further using the &quot;object&quot; type, but for some code direct use of &quot;opaque&quot; is appropriate.</p> <h3>Opaque Pointers (buffers and strings)</h3>
<p><i>C API</i></p>
<dl> 
<dt>cppreference - free &lt;https://en.cppreference.com/w/c/memory/free&gt;</dt> 
 
<dt>cppreference - malloc &lt;https://en.cppreference.com/w/c/memory/malloc&gt;</dt> 
 
<dt>cppreference - memcpy &lt;https://en.cppreference.com/w/c/string/byte/memcpy&gt;</dt> 
 
<dt>cppreference - strdup &lt;https://en.cppreference.com/w/c/string/byte/strdup&gt;</dt> 

</dl>
<p><i>Perl Source</i></p>

<pre> use FFI::Platypus 2.00;
 use FFI::Platypus::Memory qw( malloc free memcpy strdup );
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
 my $buffer = malloc 14;
 my $ptr_string = strdup(&quot;hello there!!\n&quot;);
 
 memcpy $buffer, $ptr_string, 15;
 
 print $ffi-&gt;cast('opaque' =&gt; 'string', $buffer);
 
 free $ptr_string;
 free $buffer;
</pre>
<p><i>Execute</i></p>

<pre> $ perl malloc.pl
 hello there!!
</pre>
<p><i>Discussion</i></p>
<p>Another useful application of the &quot;opaque&quot; type is for dealing with buffers, and C strings that you do not immediately need to convert into Perl strings. This example is completely contrived, but we are using &quot;malloc&quot; to create a buffer of 14 bytes. We create a C string using &quot;strdup&quot;, and then copy it into the buffer using &quot;memcpy&quot;. When we are done with the &quot;opaque&quot; pointers we can free them using &quot;free&quot; since they. (This is generally only okay when freeing memory that was allocated by &quot;malloc&quot;, which is the case for &quot;strdup&quot;).</p>
<p>These memory tools, along with others are provided by the FFI::Platypus::Memory module, which is worth reviewing when you need to manipulate memory from Perl when writing your FFI code.</p>
<p>Just to verify that the &quot;memcpy&quot; did the right thing we convert the buffer into a Perl string and print it out using the Platypus cast method.</p> <h3>Arrays</h3>
<p><i>C Source</i></p>

<pre> void
 array_reverse(int a[], int len) {
   int tmp, i;
 
   for(i=0; i &lt; len/2; i++) {
     tmp = a[i];
     a[i] = a[len-i-1];
     a[len-i-1] = tmp;
   }
 }
 
 void
 array_reverse10(int a[10]) {
   array_reverse(a, 10);
 }
</pre>
<p><i>Perl Source</i></p>

<pre> use FFI::Platypus 2.00;
 
 my $ffi = FFI::Platypus-&gt;new(
   api =&gt; 2,
   lib =&gt; './array_reverse.so',
 );
 
 $ffi-&gt;attach( array_reverse   =&gt; ['int[]','int'] );
 $ffi-&gt;attach( array_reverse10 =&gt; ['int[10]'] );
 
 my @a = (1..10);
 array_reverse10( \@a );
 print &quot;$_ &quot; for @a;
 print &quot;\n&quot;;
 
 @a = (1..20);
 array_reverse( \@a, 20 );
 print &quot;$_ &quot; for @a;
 print &quot;\n&quot;;
</pre>
<p><i>Execute</i></p>

<pre> $ cc -shared -o array_reverse.so array_reverse.c
 $ perl array_reverse.pl
 10 9 8 7 6 5 4 3 2 1
 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1
</pre>
<p><i>Discussion</i></p>
<p>Arrays in C are passed as pointers, so the C code here reverses the array in place, rather than returning it. Arrays can also be fixed or variable length. If the array is variable length the length of the array must be provided in some way. In this case we explicitly pass in a length. Another way might be to end the array with 0, if you don't otherwise expect any 0 to appear in your data. For this reason, Platypus adds a zero (or &quot;NULL&quot; in the case of pointers) element at the end of the array when passing it into a variable length array type, although we do not use it here.</p>
<p>With Platypus you can declare an array type as being either fixed or variable length. Because Perl stores arrays in completely differently than C, a temporary array is created by Platypus, passed into the C function as a pointer. When the function returns the array is re-read by Platypus and the Perl array is updated with the new values. The temporary array is then freed.</p>
<p>You can use any primitive type for arrays, even &quot;string&quot;. You can also return an array from a function. As in our discussion about strings, when you return an array the value is copied, which is usually what you want.</p> <h3>Pointers as Arrays</h3>
<p><i>C Source</i></p>

<pre> #include &lt;stdlib.h&gt;
 
 int
 array_sum(const int *a) {
   int i, sum;
   if(a == NULL)
     return -1;
   for(i=0, sum=0; a[i] != 0; i++)
     sum += a[i];
   return sum;
 }
</pre>
<p><i>Perl Source</i></p>

<pre> use FFI::Platypus 2.00;
 
 my $ffi = FFI::Platypus-&gt;new(
   api =&gt; 2,
   lib =&gt; './array_sum.so',
 );
 
 $ffi-&gt;attach( array_sum =&gt; ['int*'] =&gt; 'int' );
 
 print array_sum(undef), &quot;\n&quot;;     # -1
 print array_sum([0]), &quot;\n&quot;;       # 0
 print array_sum([1,2,3,0]), &quot;\n&quot;; # 6
</pre>
<p><i>Execute</i></p>

<pre> $ cc -shared -o array_sum.so array_sum.c
 $ perl array_sum.pl
 -1
 0
 6
</pre>
<p><i>Discussion</i></p>
<p>Starting with the Platypus version 2 API, you can also pass an array reference in to a pointer argument.</p>
<p>In C pointer and array arguments are often used somewhat interchangeably. In this example we have an &quot;array_sum&quot; function that takes a zero terminated array of integers and computes the sum. If the pointer to the array is zero (0) then we return -1 to indicate an error.</p>
<p>This is the main advantage from Perl for using pointer argument rather than an array one: the array argument will not let you pass in &quot;undef&quot; / &quot;NULL&quot;.</p> <h3>Sending Strings to GUI on Unix with libnotify</h3>
<p><i>C API</i></p>
<p>Libnotify Reference Manual &lt;https://developer-old.gnome.org/libnotify/unstable&gt;</p>
<p><i>Perl Source</i></p>

<pre> use FFI::CheckLib;
 use FFI::Platypus 2.00;
 
 my $ffi = FFI::Platypus-&gt;new(
   api =&gt; 2,
   lib =&gt; find_lib_or_die(lib =&gt; 'notify'),
 );
 
 $ffi-&gt;attach( notify_init              =&gt; ['string']                                  );
 $ffi-&gt;attach( notify_uninit            =&gt; []                                          );
 $ffi-&gt;attach( notify_notification_new  =&gt; ['string', 'string', 'string']  =&gt; 'opaque' );
 $ffi-&gt;attach( notify_notification_show =&gt; ['opaque', 'opaque']                        );
 
 my $message = join &quot;\n&quot;,
   &quot;Hello from Platypus!&quot;,
   &quot;Welcome to the fun&quot;,
   &quot;world of FFI&quot;;
 
 notify_init('Platypus Hello');
 my $n = notify_notification_new('Platypus Hello World', $message, 'dialog-information');
 notify_notification_show($n, undef);
 notify_uninit();
</pre>
<p><i>Execute</i></p>

<pre> $ perl notify.pl
</pre>
<p><i>Discussion</i></p>
<p>The GNOME project provides an API to send notifications to its desktop environment. Nothing here is particularly new: all of the types and techniques are ones that we have seen before, except we are using a third party library, instead of using our own C code or the standard C library functions.</p>
<p>When using a third party library you have to know the name or location of it, which is not typically portable, so here we use FFI::CheckLib's find_lib_or_die function. If the library is not found the script will die with a useful diagnostic. FFI::CheckLib has a number of useful features and will integrate nicely with Alien::Build based Aliens.</p> <h3>The Win32 API with MessageBoxW</h3>
<p><i>Win32 API</i></p>
<p>MessageBoxW function (winuser.h) &lt;https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-messageboxw&gt;</p>
<p><i>Perl Source</i></p>

<pre> use utf8;
 use FFI::Platypus 2.00;
 
 my $ffi = FFI::Platypus-&gt;new(
   api  =&gt; 2,
   lib  =&gt; [undef],
 );
 
 # see FFI::Platypus::Lang::Win32
 $ffi-&gt;lang('Win32');
 
 # Send a Unicode string to the Windows API MessageBoxW function.
 use constant MB_OK                   =&gt; 0x00000000;
 use constant MB_DEFAULT_DESKTOP_ONLY =&gt; 0x00020000;
 $ffi-&gt;attach( [MessageBoxW =&gt; 'MessageBox'] =&gt; [ 'HWND', 'LPCWSTR', 'LPCWSTR', 'UINT'] =&gt; 'int' );
 MessageBox(undef, &quot;I ❤️ Platypus&quot;, &quot;Confession&quot;, MB_OK|MB_DEFAULT_DESKTOP_ONLY);
</pre>
<p><i>Execute</i></p>

<pre> $ perl win32_messagebox.pl
</pre>
<p><i>Discussion</i></p>
<p>The API used by Microsoft Windows presents some unique challenges. On 32 bit systems a different ABI is used than what is used by the standard C library. It also provides a rats nest of type aliases. Finally if you want to talk Unicode to any of the Windows API you will need to use &quot;UTF-16LE&quot; instead of &quot;UTF-8&quot; which is native to Perl. (The Win32 API refers to these as &quot;LPWSTR&quot; and &quot;LPCWSTR&quot; types). As much as possible the Win32 &quot;language&quot; plugin attempts to handle these challenges transparently. For more details see FFI::Platypus::Lang::Win32.</p>
<p><i>Discussion</i></p>
<p>The libnotify library is a desktop GUI notification system for the GNOME Desktop environment. This script sends a notification event that should show up as a balloon, for me it did so in the upper right hand corner of my screen.</p> <h3>Structured Data Records (by pointer or by reference)</h3>
<p><i>C API</i></p>
<p>cppreference - localtime &lt;https://en.cppreference.com/w/c/chrono/localtime&gt;</p>
<p><i>Perl Source</i></p>

<pre> use FFI::Platypus 2.00;
 use FFI::C;
 
 my $ffi = FFI::Platypus-&gt;new(
   api =&gt; 2,
   lib =&gt; [undef],
 );
 FFI::C-&gt;ffi($ffi);
 
 package Unix::TimeStruct {
 
   FFI::C-&gt;struct(tm =&gt; [
     tm_sec    =&gt; 'int',
     tm_min    =&gt; 'int',
     tm_hour   =&gt; 'int',
     tm_mday   =&gt; 'int',
     tm_mon    =&gt; 'int',
     tm_year   =&gt; 'int',
     tm_wday   =&gt; 'int',
     tm_yday   =&gt; 'int',
     tm_isdst  =&gt; 'int',
     tm_gmtoff =&gt; 'long',
     _tm_zone  =&gt; 'opaque',
   ]);
 
   # For now 'string' is unsupported by FFI::C, but we
   # can cast the time zone from an opaque pointer to
   # string.
   sub tm_zone {
     my $self = shift;
     $ffi-&gt;cast('opaque', 'string', $self-&gt;_tm_zone);
   }
 
   # attach the C localtime function
   $ffi-&gt;attach( localtime =&gt; ['time_t*'] =&gt; 'tm', sub {
     my($inner, $class, $time) = @_;
     $time = time unless defined $time;
     $inner-&gt;(\$time);
   });
 }
 
 # now we can actually use our Unix::TimeStruct class
 my $time = Unix::TimeStruct-&gt;localtime;
 printf &quot;time is %d:%d:%d %s\n&quot;,
   $time-&gt;tm_hour,
   $time-&gt;tm_min,
   $time-&gt;tm_sec,
   $time-&gt;tm_zone;
</pre>
<p><i>Execute</i></p>

<pre> $ perl time_struct.pl
 time is 3:48:19 MDT
</pre>
<p><i>Discussion</i></p>
<p>C and other machine code languages frequently provide interfaces that include structured data records (defined using the &quot;struct&quot; keyword in C). Some libraries will provide an API which you are expected to read or write before and/or after passing them along to the library.</p>
<p>For C pointers to &quot;strict&quot;, &quot;union&quot;, nested &quot;struct&quot; and nested &quot;union&quot; structures, the easiest interface to use is via FFI::C. If you are working with a &quot;struct&quot; that must be passed by value (not pointers), then you will want to use FFI::Platypus::Record class instead. We will discuss an example of that next.</p>
<p>The C &quot;localtime&quot; function takes a pointer to a C struct. We simply define the members of the struct using the FFI::C &quot;struct&quot; method. Because we used the &quot;ffi&quot; method to tell FFI::C to use our local instance of FFI::Platypus it registers the &quot;tm&quot; type for us, and we can just start using it as a return type!</p> <h3>Structured Data Records (on stack or by value)</h3>
<p><i>C Source</i></p>

<pre> #include &lt;stdint.h&gt;
 #include &lt;string.h&gt;
 
 typedef struct color_t {
    char    name[8];
    uint8_t red;
    uint8_t green;
    uint8_t blue;
 } color_t;
 
 color_t
 color_increase_red(color_t color, uint8_t amount)
 {
   strcpy(color.name, &quot;reddish&quot;);
   color.red += amount;
   return color;
 }
</pre>
<p><i>Perl Source</i></p>

<pre> use FFI::Platypus 2.00;
 
 my $ffi = FFI::Platypus-&gt;new(
   api =&gt; 2,
   lib =&gt; './color.so'
 );
 
 package Color {
 
   use FFI::Platypus::Record;
   use overload
     '&quot;&quot;' =&gt; sub { shift-&gt;as_string },
     bool =&gt; sub { 1 }, fallback =&gt; 1;
 
   record_layout_1($ffi,
     'string(8)' =&gt; 'name', qw(
     uint8     red
     uint8     green
     uint8     blue
   ));
 
   sub as_string {
     my($self) = @_;
     sprintf &quot;%s: [red:%02x green:%02x blue:%02x]&quot;,
       $self-&gt;name, $self-&gt;red, $self-&gt;green, $self-&gt;blue;
   }
 
 }
 
 $ffi-&gt;type('record(Color)' =&gt; 'color_t');
 $ffi-&gt;attach( color_increase_red =&gt; ['color_t','uint8'] =&gt; 'color_t' );
 
 my $gray = Color-&gt;new(
   name  =&gt; 'gray',
   red   =&gt; 0xDC,
   green =&gt; 0xDC,
   blue  =&gt; 0xDC,
 );
 
 my $slightly_red = color_increase_red($gray, 20);
 
 print &quot;$gray\n&quot;;
 print &quot;$slightly_red\n&quot;;
</pre>
<p><i>Execute</i></p>

<pre> $ cc -shared -o color.so color.c
 $ perl color.pl
 gray: [red:dc green:dc blue:dc]
 reddish: [red:f0 green:dc blue:dc]
</pre>
<p><i>Discussion</i></p>
<p>In the C source of this example, we pass a C &quot;struct&quot; by value by copying it onto the stack. On the Perl side we create a &quot;Color&quot; class using FFI::Platypus::Record, which allows us to pass the structure the way the C source wants us to.</p>
<p>Generally you should only reach for FFI::Platypus::Record if you need to pass small records on the stack like this. For more complicated (including nested) data you want to use FFI::C using pointers.</p> <h3>Avoiding Copy Using Memory Windows (with libzmq3)</h3>
<p><i>C API</i></p>
<p>ØMQ/3.2.6 API Reference &lt;http://api.zeromq.org/3-2:_start&gt;</p>
<p><i>Perl Source</i></p>

<pre> use constant ZMQ_IO_THREADS  =&gt; 1;
 use constant ZMQ_MAX_SOCKETS =&gt; 2;
 use constant ZMQ_REQ =&gt; 3;
 use constant ZMQ_REP =&gt; 4;
 use FFI::CheckLib qw( find_lib_or_die );
 use FFI::Platypus 2.00;
 use FFI::Platypus::Memory qw( malloc );
 use FFI::Platypus::Buffer qw( scalar_to_buffer window );
 
 my $endpoint = &quot;ipc://zmq-ffi-$$&quot;;
 my $ffi = FFI::Platypus-&gt;new(
   api =&gt; 2,
   lib =&gt; find_lib_or_die lib =&gt; 'zmq',
 );
 
 $ffi-&gt;attach(zmq_version =&gt; ['int*', 'int*', 'int*'] =&gt; 'void');
 
 my($major,$minor,$patch);
 zmq_version(\$major, \$minor, \$patch);
 print &quot;libzmq version $major.$minor.$patch\n&quot;;
 die &quot;this script only works with libzmq 3 or better&quot; unless $major &gt;= 3;
 
 $ffi-&gt;type('opaque'       =&gt; 'zmq_context');
 $ffi-&gt;type('opaque'       =&gt; 'zmq_socket');
 $ffi-&gt;type('opaque'       =&gt; 'zmq_msg_t');
 $ffi-&gt;attach(zmq_ctx_new  =&gt; [] =&gt; 'zmq_context');
 $ffi-&gt;attach(zmq_ctx_set  =&gt; ['zmq_context', 'int', 'int'] =&gt; 'int');
 $ffi-&gt;attach(zmq_socket   =&gt; ['zmq_context', 'int'] =&gt; 'zmq_socket');
 $ffi-&gt;attach(zmq_connect  =&gt; ['opaque', 'string'] =&gt; 'int');
 $ffi-&gt;attach(zmq_bind     =&gt; ['zmq_socket', 'string'] =&gt; 'int');
 $ffi-&gt;attach(zmq_send     =&gt; ['zmq_socket', 'opaque', 'size_t', 'int'] =&gt; 'int');
 $ffi-&gt;attach(zmq_msg_init =&gt; ['zmq_msg_t'] =&gt; 'int');
 $ffi-&gt;attach(zmq_msg_recv =&gt; ['zmq_msg_t', 'zmq_socket', 'int'] =&gt; 'int');
 $ffi-&gt;attach(zmq_msg_data =&gt; ['zmq_msg_t'] =&gt; 'opaque');
 $ffi-&gt;attach(zmq_errno    =&gt; [] =&gt; 'int');
 $ffi-&gt;attach(zmq_strerror =&gt; ['int'] =&gt; 'string');
 
 my $context = zmq_ctx_new();
 zmq_ctx_set($context, ZMQ_IO_THREADS, 1);
 
 my $socket1 = zmq_socket($context, ZMQ_REQ);
 zmq_connect($socket1, $endpoint);
 
 my $socket2 = zmq_socket($context, ZMQ_REP);
 zmq_bind($socket2, $endpoint);
 
 { # send
   our $sent_message = &quot;hello there&quot;;
   my($pointer, $size) = scalar_to_buffer $sent_message;
   my $r = zmq_send($socket1, $pointer, $size, 0);
   die zmq_strerror(zmq_errno()) if $r == -1;
 }
 
 { # recv
   my $msg_ptr  = malloc 100;
   zmq_msg_init($msg_ptr);
   my $size     = zmq_msg_recv($msg_ptr, $socket2, 0);
   die zmq_strerror(zmq_errno()) if $size == -1;
   my $data_ptr = zmq_msg_data($msg_ptr);
   window(my $recv_message, $data_ptr, $size);
   print &quot;recv_message = $recv_message\n&quot;;
 }
</pre>
<p><i>Execute</i></p>

<pre> $ perl zmq3.pl
 libzmq version 4.3.4
 recv_message = hello there
</pre>
<p><i>Discussion</i></p>
<p>ØMQ is a high-performance asynchronous messaging library. There are a few things to note here.</p>
<p>Firstly, sometimes there may be multiple versions of a library in the wild and you may need to verify that the library on a system meets your needs (alternatively you could support multiple versions and configure your bindings dynamically). Here we use &quot;zmq_version&quot; to ask libzmq which version it is.</p>
<p>&quot;zmq_version&quot; returns the version number via three integer pointer arguments, so we use the pointer to integer type: &quot;int *&quot;. In order to pass pointer types, we pass a reference. In this case it is a reference to an undefined value, because zmq_version will write into the pointers the output values, but you can also pass in references to integers, floating point values and opaque pointer types. When the function returns the $major variable (and the others) has been updated and we can use it to verify that it supports the API that we require.</p>
<p>Finally we attach the necessary functions, send and receive a message. When we receive we use the FFI::Platypus::Buffer function &quot;window&quot; instead of &quot;buffer_to_scalar&quot;. They have a similar effect in that the provide a scalar from a region of memory, but &quot;window&quot; doesn't have to copy any data, so it is cheaper to call. The only downside is that a windowed scalar like this is read-only.</p> <h3>libarchive</h3>
<p><i>C Documentation</i></p>
<p>&lt;https://www.libarchive.org/&gt;</p>
<p><i>Perl Source</i></p>

<pre> use FFI::Platypus 2.00;
 use FFI::CheckLib qw( find_lib_or_die );
 
 # This example uses FreeBSD's libarchive to list the contents of any
 # archive format that it suppors.  We've also filled out a part of
 # the ArchiveWrite class that could be used for writing archive formats
 # supported by libarchive
 
 my $ffi = FFI::Platypus-&gt;new(
   api =&gt; 2,
   lib =&gt; find_lib_or_die(lib =&gt; 'archive'),
 );
 $ffi-&gt;type('object(Archive)'      =&gt; 'archive_t');
 $ffi-&gt;type('object(ArchiveRead)'  =&gt; 'archive_read_t');
 $ffi-&gt;type('object(ArchiveWrite)' =&gt; 'archive_write_t');
 $ffi-&gt;type('object(ArchiveEntry)' =&gt; 'archive_entry_t');
 
 package Archive {
   # base class is &quot;abstract&quot; having no constructor or destructor
 
   $ffi-&gt;mangler(sub {
     my($name) = @_;
     &quot;archive_$name&quot;;
   });
   $ffi-&gt;attach( error_string =&gt; ['archive_t'] =&gt; 'string' );
 }
 
 package ArchiveRead {
   our @ISA = qw( Archive );
 
   $ffi-&gt;mangler(sub {
     my($name) = @_;
     &quot;archive_read_$name&quot;;
   });
 
   $ffi-&gt;attach( new                   =&gt; ['string']                        =&gt; 'archive_read_t' );
   $ffi-&gt;attach( [ free =&gt; 'DESTROY' ] =&gt; ['archive_t']                                         );
   $ffi-&gt;attach( support_filter_all    =&gt; ['archive_t']                     =&gt; 'int'            );
   $ffi-&gt;attach( support_format_all    =&gt; ['archive_t']                     =&gt; 'int'            );
   $ffi-&gt;attach( open_filename         =&gt; ['archive_t','string','size_t']   =&gt; 'int'            );
   $ffi-&gt;attach( next_header2          =&gt; ['archive_t', 'archive_entry_t' ] =&gt; 'int'            );
   $ffi-&gt;attach( data_skip             =&gt; ['archive_t']                     =&gt; 'int'            );
   # ... define additional read methods
 }
 
 package ArchiveWrite {
 
   our @ISA = qw( Archive );
 
   $ffi-&gt;mangler(sub {
     my($name) = @_;
     &quot;archive_write_$name&quot;;
   });
 
   $ffi-&gt;attach( new                   =&gt; ['string'] =&gt; 'archive_write_t' );
   $ffi-&gt;attach( [ free =&gt; 'DESTROY' ] =&gt; ['archive_write_t'] );
   # ... define additional write methods
 }
 
 package ArchiveEntry {
 
   $ffi-&gt;mangler(sub {
     my($name) = @_;
     &quot;archive_entry_$name&quot;;
   });
 
   $ffi-&gt;attach( new =&gt; ['string']     =&gt; 'archive_entry_t' );
   $ffi-&gt;attach( [ free =&gt; 'DESTROY' ] =&gt; ['archive_entry_t'] );
   $ffi-&gt;attach( pathname              =&gt; ['archive_entry_t'] =&gt; 'string' );
   # ... define additional entry methods
 }
 
 use constant ARCHIVE_OK =&gt; 0;
 
 # this is a Perl version of the C code here:
 # https://github.com/libarchive/libarchive/wiki/Examples#List_contents_of_Archive_stored_in_File
 
 my $archive_filename = shift @ARGV;
 unless(defined $archive_filename)
 {
   print &quot;usage: $0 archive.tar\n&quot;;
   exit;
 }
 
 my $archive = ArchiveRead-&gt;new;
 $archive-&gt;support_filter_all;
 $archive-&gt;support_format_all;
 
 my $r = $archive-&gt;open_filename($archive_filename, 1024);
 die &quot;error opening $archive_filename: &quot;, $archive-&gt;error_string
   unless $r == ARCHIVE_OK;
 
 my $entry = ArchiveEntry-&gt;new;
 
 while($archive-&gt;next_header2($entry) == ARCHIVE_OK)
 {
   print $entry-&gt;pathname, &quot;\n&quot;;
   $archive-&gt;data_skip;
 }
</pre>
<p><i>Execute</i></p>

<pre> $ perl archive_object.pl archive.tar
 archive.pl
 archive_object.pl
</pre>
<p><i>Discussion</i></p>
<p>libarchive is the implementation of &quot;tar&quot; for FreeBSD provided as a library and available on a number of platforms.</p>
<p>One interesting thing about libarchive is that it provides a kind of object oriented interface via opaque pointers. This example creates an abstract class &quot;Archive&quot;, and concrete classes &quot;ArchiveWrite&quot;, &quot;ArchiveRead&quot; and &quot;ArchiveEntry&quot;. The concrete classes can even be inherited from and extended just like any Perl classes because of the way the custom types are implemented. We use Platypus's &quot;object&quot; type for this implementation, which is a wrapper around an &quot;opaque&quot; (can also be an integer) type that is blessed into a particular class.</p>
<p>Another advanced feature of this example is that we define a mangler to modify the symbol resolution for each class. This means we can do this when we define a method for Archive:</p>

<pre> $ffi-&gt;attach( support_filter_all =&gt; ['archive_t'] =&gt; 'int' );
</pre>
<p>Rather than this:</p>

<pre> $ffi-&gt;attach(
   [ archive_read_support_filter_all =&gt; 'support_read_filter_all' ] =&gt;
   ['archive_t'] =&gt; 'int' );
 );
</pre>
<p>As nice as &quot;libarchive&quot; is, note that we have to shoehorn then &quot;archive_free&quot; function name into the Perl convention of using &quot;DESTROY&quot; as the destructor. We can easily do that for just this one function with:</p>

<pre> $ffi-&gt;attach( [ free =&gt; 'DESTROY' ] =&gt; ['archive_t'] );
</pre>
<p>The &quot;libarchive&quot; is a large library with hundreds of methods. For comprehensive FFI bindings for &quot;libarchive&quot; see Archive::Libarchive.</p> <h3>unix open</h3>
<p><i>C API</i></p>
<p>Input-output system calls in C &lt;https://www.geeksforgeeks.org/input-output-system-calls-c-create-open-close-read-write/&gt;</p>
<p><i>Perl Source</i></p>

<pre> use FFI::Platypus 2.00;
 
 {
   package FD;
 
   use constant O_RDONLY =&gt; 0;
   use constant O_WRONLY =&gt; 1;
   use constant O_RDWR   =&gt; 2;
 
   use constant IN  =&gt; bless \do { my $in=0  }, __PACKAGE__;
   use constant OUT =&gt; bless \do { my $out=1 }, __PACKAGE__;
   use constant ERR =&gt; bless \do { my $err=2 }, __PACKAGE__;
 
   my $ffi = FFI::Platypus-&gt;new( api =&gt; 2, lib =&gt; [undef]);
 
   $ffi-&gt;type('object(FD,int)' =&gt; 'fd');
 
   $ffi-&gt;attach( [ 'open' =&gt; 'new' ] =&gt; [ 'string', 'int', 'mode_t' ] =&gt; 'fd' =&gt; sub {
     my($xsub, $class, $fn, @rest) = @_;
     my $fd = $xsub-&gt;($fn, @rest);
     die &quot;error opening $fn $!&quot; if $$fd == -1;
     $fd;
   });
 
   $ffi-&gt;attach( write =&gt; ['fd', 'string', 'size_t' ] =&gt; 'ssize_t' );
   $ffi-&gt;attach( read  =&gt; ['fd', 'string', 'size_t' ] =&gt; 'ssize_t' );
   $ffi-&gt;attach( close =&gt; ['fd'] =&gt; 'int' );
 }
 
 my $fd = FD-&gt;new(&quot;file_handle.txt&quot;, FD::O_RDONLY);
 
 my $buffer = &quot;\0&quot; x 10;
 
 while(my $br = $fd-&gt;read($buffer, 10))
 {
   FD::OUT-&gt;write($buffer, $br);
 }
 
 $fd-&gt;close;
</pre>
<p><i>Execute</i></p>

<pre> $ perl file_handle.pl
 Hello World
</pre>
<p><i>Discussion</i></p>
<p>The Unix file system calls use an integer handle for each open file. We can use the same &quot;object&quot; type that we used for libarchive above, except we let platypus know that the underlying type is &quot;int&quot; instead of &quot;opaque&quot; (the latter being the default for the &quot;object&quot; type). Mainly just for demonstration since Perl has much better IO libraries, but now we have an OO interface to the Unix IO functions.</p> <h3>Varadic Functions (with libcurl)</h3>
<p><i>C API</i></p>
<dl> 
<dt>curl_easy_init &lt;https://curl.se/libcurl/c/curl_easy_init.html&gt;</dt> 
 
<dt>curl_easy_setopt &lt;https://curl.se/libcurl/c/curl_easy_setopt.html&gt;</dt> 
 
<dt>curl_easy_perform &lt;https://curl.se/libcurl/c/curl_easy_perform.html&gt;</dt> 
 
<dt>curl_easy_cleanup &lt;https://curl.se/libcurl/c/curl_easy_cleanup.html&gt;</dt> 
 
<dt>CURLOPT_URL &lt;https://curl.se/libcurl/c/CURLOPT_URL.html&gt;</dt> 

</dl>
<p><i>Perl Source</i></p>

<pre> use FFI::Platypus 2.00;
 use FFI::CheckLib qw( find_lib_or_die );
 use constant CURLOPT_URL =&gt; 10002;
 
 my $ffi = FFI::Platypus-&gt;new(
   api =&gt; 2,
   lib =&gt; find_lib_or_die(lib =&gt; 'curl'),
 );
 
 my $curl_handle = $ffi-&gt;function( 'curl_easy_init' =&gt; [] =&gt; 'opaque' )
                       -&gt;call;
 
 $ffi-&gt;function( 'curl_easy_setopt' =&gt; ['opaque', 'enum' ] =&gt; ['string'] )
     -&gt;call($curl_handle, CURLOPT_URL, &quot;https://pl.atypus.org&quot; );
 
 $ffi-&gt;function( 'curl_easy_perform' =&gt; ['opaque' ] =&gt; 'enum' )
     -&gt;call($curl_handle);
 
 $ffi-&gt;function( 'curl_easy_cleanup' =&gt; ['opaque' ] )
     -&gt;call($curl_handle);
</pre>
<p><i>Execute</i></p>

<pre> $ perl curl.pl
 &lt;!doctype html&gt;
 &lt;html lang=&quot;en&quot;&gt;
   &lt;head&gt;
     &lt;meta charset=&quot;utf-8&quot; /&gt;
     &lt;title&gt;pl.atypus.org - Home for the Perl Platypus Project&lt;/title&gt;
 ...
</pre>
<p><i>Discussion</i></p>
<p>The libcurl &lt;https://curl.se/&gt; library makes extensive use of &quot;varadic&quot; functions.</p>
<p>The C programming language and ABI have the concept of &quot;varadic&quot; functions that can take a variable number and variable type of arguments. Assuming you have a &quot;libffi&quot; that supports it (and most modern systems should), then you can create bindings to a varadic function by providing two sets of array references, one for the fixed arguments (for reasons, C varadic functions must have at least one) and one for variable arguments. In this example we call &quot;curl_easy_setopt&quot; as a varadic function.</p>
<p>For functions that have a large or infinite number of possible signatures it may be impracticable or impossible to attach them all. You can instead do as we did in this example, create a function object using the function method and call it immediately. This is not as performant either when you create or call as using the attach method, but in some cases the performance penalty may be worth it or unavoidable.</p> <h3>Callbacks (with libcurl)</h3>
<p><i>C API</i></p>
<dl> 
<dt>curl_easy_init &lt;https://curl.se/libcurl/c/curl_easy_init.html&gt;</dt> 
 
<dt>curl_easy_setopt &lt;https://curl.se/libcurl/c/curl_easy_setopt.html&gt;</dt> 
 
<dt>curl_easy_perform &lt;https://curl.se/libcurl/c/curl_easy_perform.html&gt;</dt> 
 
<dt>curl_easy_cleanup &lt;https://curl.se/libcurl/c/curl_easy_cleanup.html&gt;</dt> 
 
<dt>CURLOPT_URL &lt;https://curl.se/libcurl/c/CURLOPT_URL.html&gt;</dt> 
 
<dt>CURLOPT_WRITEFUNCTION &lt;https://curl.se/libcurl/c/CURLOPT_WRITEFUNCTION.html&gt;</dt> 

</dl>
<p><i>Perl Source</i></p>

<pre> use FFI::Platypus 2.00;
 use FFI::CheckLib qw( find_lib_or_die );
 use FFI::Platypus::Buffer qw( window );
 use constant CURLOPT_URL           =&gt; 10002;
 use constant CURLOPT_WRITEFUNCTION =&gt; 20011;
 
 my $ffi = FFI::Platypus-&gt;new(
   api =&gt; 2,
   lib =&gt; find_lib_or_die(lib =&gt; 'curl'),
 );
 
 my $curl_handle = $ffi-&gt;function( 'curl_easy_init' =&gt; [] =&gt; 'opaque' )
                       -&gt;call;
 
 $ffi-&gt;function( 'curl_easy_setopt' =&gt; [ 'opaque', 'enum' ] =&gt; ['string'] )
     -&gt;call($curl_handle, CURLOPT_URL, &quot;https://pl.atypus.org&quot; );
 
 my $html;
 
 my $closure = $ffi-&gt;closure(sub {
   my($ptr, $len, $num, $user) = @_;
   window(my $buf, $ptr, $len*$num);
   $html .= $buf;
   return $len*$num;
 });
 
 $ffi-&gt;function( 'curl_easy_setopt' =&gt; [ 'opaque', 'enum' ] =&gt; ['(opaque,size_t,size_t,opaque)-&gt;size_t'] =&gt; 'enum' )
     -&gt;call($curl_handle, CURLOPT_WRITEFUNCTION, $closure);
 
 $ffi-&gt;function( 'curl_easy_perform' =&gt; [ 'opaque' ] =&gt; 'enum' )
     -&gt;call($curl_handle);
 
 $ffi-&gt;function( 'curl_easy_cleanup' =&gt; [ 'opaque' ] )
     -&gt;call($curl_handle);
 
 if($html =~ /&lt;title&gt;(.*?)&lt;\/title&gt;/) {
   print &quot;$1\n&quot;;
 }
</pre>
<p><i>Execute</i></p>

<pre> $ perl curl_callback.pl
 pl.atypus.org - Home for the Perl Platypus Project
</pre>
<p><i>Discussion</i></p>
<p>This example is similar to the previous one, except instead of letting libcurl &lt;https://curl.se&gt; write the content body to &quot;STDOUT&quot;, we give it a callback to send the data to instead. The closure method can be used to create a callback function pointer that can be called from C. The type for the callback is in the form &quot;(arg_type,arg_type,etc)-&gt;return_type&quot; where the argument types are in parentheticals with an arrow between the argument types and the return type.</p>
<p>Inside the closure or callback we use the window function from FFI::Platypus::Buffer again to avoid an <i>extra</i> copy. We still have to copy the buffer to append it to $hmtl but it is at least one less copy.</p> <h3>bundle your own code</h3>
<p><i>C Source</i></p>
<p>&quot;ffi/foo.c&quot;:</p>

<pre> #include &lt;ffi_platypus_bundle.h&gt;
 #include &lt;string.h&gt;
 
 typedef struct {
   char *name;
   int value;
 } foo_t;
 
 foo_t*
 foo__new(const char *class_name, const char *name, int value) {
   (void)class_name;
   foo_t *self = malloc( sizeof( foo_t ) );
   self-&gt;name = strdup(name);
   self-&gt;value = value;
   return self;
 }
 
 const char *
 foo__name(foo_t *self) {
   return self-&gt;name;
 }
 
 int
 foo__value(foo_t *self) {
   return self-&gt;value;
 }
 
 void
 foo__DESTROY(foo_t *self) {
   free(self-&gt;name);
   free(self);
 }
</pre>
<p><i>Perl Source</i></p>
<p>&quot;lib/Foo.pm&quot;:</p>

<pre> package Foo;
 
 use strict;
 use warnings;
 use FFI::Platypus 2.00;
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
 
 $ffi-&gt;type('object(Foo)' =&gt; 'foo_t');
 $ffi-&gt;mangler(sub {
   my $name = shift;
   $name =~ s/^/foo__/;
   $name;
 });
 
 $ffi-&gt;bundle;
 
 $ffi-&gt;attach( new =&gt;     [ 'string', 'string', 'int' ] =&gt; 'foo_t'  );
 $ffi-&gt;attach( name =&gt;    [ 'foo_t' ]                   =&gt; 'string' );
 $ffi-&gt;attach( value =&gt;   [ 'foo_t' ]                   =&gt; 'int'    );
 $ffi-&gt;attach( DESTROY =&gt; [ 'foo_t' ]                   =&gt; 'void'   );
 
 1;
</pre>
<p>&quot;t/foo.t&quot;:</p>

<pre> use Test2::V0;
 use Foo;
 
 my $foo = Foo-&gt;new(&quot;platypus&quot;, 10);
 isa_ok $foo, 'Foo';
 is $foo-&gt;name, &quot;platypus&quot;;
 is $foo-&gt;value, 10;
 
 done_testing;
</pre>
<p>&quot;Makefile.PL&quot;:</p>

<pre> use ExtUtils::MakeMaker;
 use FFI::Build::MM;
 my $fbmm = FFI::Build::MM-&gt;new;
 WriteMakefile(
   $fbmm-&gt;mm_args(
     NAME     =&gt; 'Foo',
     DISTNAME =&gt; 'Foo',
     VERSION  =&gt; '1.00',
     # ...
   )
 );
 
 sub MY::postamble
 {
   $fbmm-&gt;mm_postamble;
 }
</pre>
<p><i>Execute</i></p>
<p>With prove:</p>

<pre> $ prove -lvm
 t/foo.t ..
 # Seeded srand with seed '20221105' from local date.
 ok 1 - Foo=SCALAR-&gt;isa('Foo')
 ok 2
 ok 3
 1..3
 ok
 All tests successful.
 Files=1, Tests=3,  0 wallclock secs ( 0.00 usr  0.00 sys +  0.10 cusr  0.00 csys =  0.10 CPU)
 Result: PASS
</pre>
<p>With ExtUtils::MakeMaker:</p>

<pre> $ perl Makefile.PL
 Generating a Unix-style Makefile
 Writing Makefile for Foo
 Writing MYMETA.yml and MYMETA.json
 $ make
 cp lib/Foo.pm blib/lib/Foo.pm
 &quot;/home/ollisg/opt/perl/5.37.5/bin/perl5.37.5&quot; -MFFI::Build::MM=cmd -e fbx_build
 CC ffi/foo.c
 LD blib/lib/auto/share/dist/Foo/lib/libFoo.so
 $ make test
 &quot;/home/ollisg/opt/perl/5.37.5/bin/perl5.37.5&quot; -MFFI::Build::MM=cmd -e fbx_build
 &quot;/home/ollisg/opt/perl/5.37.5/bin/perl5.37.5&quot; -MFFI::Build::MM=cmd -e fbx_test
 PERL_DL_NONLAZY=1 &quot;/home/ollisg/opt/perl/5.37.5/bin/perl5.37.5&quot; &quot;-MExtUtils::Command::MM&quot; &quot;-MTest::Harness&quot; &quot;-e&quot; &quot;undef *Test::Harness::Switches; test_harness(0, 'blib/lib', 'blib/arch')&quot; t/*.t
 t/foo.t .. ok
 All tests successful.
 Files=1, Tests=3,  1 wallclock secs ( 0.00 usr  0.00 sys +  0.03 cusr  0.00 csys =  0.03 CPU)
 Result: PASS
</pre>
<p><i>Discussion</i></p>
<p>You can bundle your own C code with your Perl extension. There are a number of reasons you might want to do this Sometimes you need to optimize a tight loop for speed. Or you might need a little bit of glue code for your bindings to a library that isn't inherently FFI friendly. Either way what you want is the FFI::Build system on the install step and the FFI::Platypus::Bundle interface on the runtime step. If you are using Dist::Zilla for your distribution, you will also want to check out the Dist::Zilla::Plugin::FFI::Build plugin to make this as painless as possible.</p>
<p>One of the nice things about the bundle interface is that it is smart enough to work with either App::Prove or ExtUtils::MakeMaker. This means, unlike XS, you do not need to explicitly compile your C code in development mode, that will be done for you when you call &quot;$ffi-&gt;bundle&quot;</p> <h2>FAQ</h2> <h3>How do I get constants defined as macros in C header files</h3>
<p>This turns out to be a challenge for any language calling into C, which frequently uses &quot;#define&quot; macros to define constants like so:</p>

<pre> #define FOO_STATIC  1
 #define FOO_DYNAMIC 2
 #define FOO_OTHER   3
</pre>
<p>As macros are expanded and their definitions are thrown away by the C pre-processor there isn't any way to get the name/value mappings from the compiled dynamic library.</p>
<p>You can manually create equivalent constants in your Perl source:</p>

<pre> use constant FOO_STATIC  =&gt; 1;
 use constant FOO_DYNAMIC =&gt; 2;
 use constant FOO_OTHER   =&gt; 3;
</pre>
<p>If there are a lot of these types of constants you might want to consider using a tool (Convert::Binary::C can do this) that can extract the constants for you.</p>
<p>See also the &quot;Integer constants&quot; example in FFI::Platypus::Type.</p>
<p>You can also use the new Platypus bundle interface to define Perl constants from C space. This is more reliable, but does require a compiler at install time. It is recommended mainly for writing bindings against libraries that have constants that can vary widely from platform to platform. See FFI::Platypus::Constant for details.</p> <h3>What about enums?</h3>
<p>The C enum types are integers. The underlying type is up to the platform, so Platypus provides &quot;enum&quot; and &quot;senum&quot; types for unsigned and singed enums respectively. At least some compilers treat signed and unsigned enums as different types. The enum <i>values</i> are essentially the same as macro constants described above from an FFI perspective. Thus the process of defining enum values is identical to the process of defining macro constants in Perl.</p>
<p>For more details on enumerated types see &quot;Enum types&quot; in FFI::Platypus::Type.</p>
<p>There is also a type plugin (FFI::Platypus::Type::Enum) that can be helpful in writing interfaces that use enums.</p> <h3>Memory leaks</h3>
<p>There are a couple places where memory is allocated, but never deallocated that may look like memory leaks by tools designed to find memory leaks like valgrind. This memory is intended to be used for the lifetime of the perl process so there normally this isn't a problem unless you are embedding a Perl interpreter which doesn't closely match the lifetime of your overall application.</p>
<p>Specifically:</p>
<dl> 
<dt>type cache</dt> 
<dd>some types are cached and not freed. These are needed as long as there are FFI functions that could be called.</dd> 
<dt>attached functions</dt> 
<dd>Attaching a function as an xsub will definitely allocate memory that won't be freed because the xsub could be called at any time, including in &quot;END&quot; blocks.</dd>
</dl>
<p>The Platypus team plans on adding a hook to free some of this &quot;leaked&quot; memory for use cases where Perl and Platypus are embedded in a larger application where the lifetime of the Perl process is significantly smaller than the overall lifetime of the whole process.</p> <h3>I get seg faults on some platforms but not others with a library using pthreads.</h3>
<p>On some platforms, Perl isn't linked with &quot;libpthreads&quot; if Perl threads are not enabled. On some platforms this doesn't seem to matter, &quot;libpthreads&quot; can be loaded at runtime without much ill-effect. (Linux from my experience doesn't seem to mind one way or the other). Some platforms are not happy about this, and about the only thing that you can do about it is to build Perl such that it links with &quot;libpthreads&quot; even if it isn't a threaded Perl.</p>
<p>This is not really an FFI issue, but a Perl issue, as you will have the same problem writing XS code for the such libraries.</p> <h3>Doesn't work on Perl 5.10.0.</h3>
<p>The first point release of Perl 5.10 was buggy, and is not supported by Platypus. Please upgrade to a newer Perl.</p> <h2>CAVEATS</h2>
<p>Platypus and Native Interfaces like libffi rely on the availability of dynamic libraries. Things not supported include:</p>
<dl> 
<dt>Systems that lack dynamic library support</dt> 
<dd>Like MS-DOS</dd> 
<dt>Systems that are not supported by libffi</dt> 
<dd>Like OpenVMS</dd> 
<dt>Languages that do not support using dynamic libraries from other languages</dt> 
<dd>This used to be the case with Google's Go, but is no longer the case. This is a problem for C / XS code as well.</dd> 
<dt>Languages that do not compile to machine code</dt> 
<dd>Like .NET based languages and Java.</dd>
</dl>
<p>The documentation has a bias toward using FFI / Platypus with C. This is my fault, as my background mainly in C/C++ programmer (when I am not writing Perl). In many places I use &quot;C&quot; as a short form for &quot;any language that can generate machine code and is callable from C&quot;. I welcome pull requests to the Platypus core to address this issue. In an attempt to ease usage of Platypus by non C programmers, I have written a number of foreign language plugins for various popular languages (see the SEE ALSO below). These plugins come with examples specific to those languages, and documentation on common issues related to using those languages with FFI. In most cases these are available for easy adoption for those with the know-how or the willingness to learn. If your language doesn't have a plugin YET, that is just because you haven't written it yet.</p> <h2>SUPPORT</h2>
<p>The intent of the &quot;FFI-Platypus&quot; team is to support the same versions of Perl that are supported by the Perl toolchain. As of this writing that means 5.16 and better.</p>
<p>IRC: #native on irc.perl.org</p>
<p>(click for instant chat room login) &lt;http://chat.mibbit.com/#native@irc.perl.org&gt;</p>
<p>If something does not work the way you think it should, or if you have a feature request, please open an issue on this project's GitHub Issue tracker:</p>
<p>&lt;https://github.com/perlFFI/FFI-Platypus/issues&gt;</p> <h2>CONTRIBUTING</h2>
<p>If you have implemented a new feature or fixed a bug then you may make a pull request on this project's GitHub repository:</p>
<p>&lt;https://github.com/PerlFFI/FFI-Platypus/pulls&gt;</p>
<p>This project is developed using Dist::Zilla. The project's git repository also comes with the &quot;Makefile.PL&quot; file necessary for building, testing (and even installing if necessary) without Dist::Zilla. Please keep in mind though that these files are generated so if changes need to be made to those files they should be done through the project's &quot;dist.ini&quot; file. If you do use Dist::Zilla and already have the necessary plugins installed, then I encourage you to run &quot;dzil test&quot; before making any pull requests. This is not a requirement, however, I am happy to integrate especially smaller patches that need tweaking to fit the project standards. I may push back and ask you to write a test case or alter the formatting of a patch depending on the amount of time I have and the amount of code that your patch touches.</p>
<p>This project's GitHub issue tracker listed above is not Write-Only. If you want to contribute then feel free to browse through the existing issues and see if there is something you feel you might be good at and take a whack at the problem. I frequently open issues myself that I hope will be accomplished by someone in the future but do not have time to immediately implement myself.</p>
<p>Another good area to help out in is documentation. I try to make sure that there is good document coverage, that is there should be documentation describing all the public features and warnings about common pitfalls, but an outsider's or alternate view point on such things would be welcome; if you see something confusing or lacks sufficient detail I encourage documentation only pull requests to improve things.</p>
<p>The Platypus distribution comes with a test library named &quot;libtest&quot; that is normally automatically built by &quot;./Build test&quot;. If you prefer to use &quot;prove&quot; or run tests directly, you can use the &quot;./Build libtest&quot; command to build it. Example:</p>

<pre> % perl Makefile.PL
 % make
 % make ffi-test
 % prove -bv t
 # or an individual test
 % perl -Mblib t/ffi_platypus_memory.t
</pre>
<p>The build process also respects these environment variables:</p>
<dl> 
<dt>FFI_PLATYPUS_DEBUG_FAKE32</dt> 
<dd>When building Platypus on 32 bit Perls, it will use the Math::Int64 C API and make Math::Int64 a prerequisite. Setting this environment variable will force Platypus to build with both of those options on a 64 bit Perl as well.  <pre> % env FFI_PLATYPUS_DEBUG_FAKE32=1 perl Makefile.PL
 DEBUG_FAKE32:
   + making Math::Int64 a prereq
   + Using Math::Int64's C API to manipulate 64 bit values
 Generating a Unix-style Makefile
 Writing Makefile for FFI::Platypus
 Writing MYMETA.yml and MYMETA.json
 %
    </pre> </dd> 
<dt>FFI_PLATYPUS_NO_ALLOCA</dt> 
<dd>Platypus uses the non-standard and somewhat controversial C function &quot;alloca&quot; by default on platforms that support it. I believe that Platypus uses it responsibly to allocate small amounts of memory for argument type parameters, and does not use it to allocate large structures like arrays or buffers. If you prefer not to use &quot;alloca&quot; despite these precautions, then you can turn its use off by setting this environment variable when you run &quot;Makefile.PL&quot;:  <pre> helix% env FFI_PLATYPUS_NO_ALLOCA=1 perl Makefile.PL
 NO_ALLOCA:
   + alloca() will not be used, even if your platform supports it.
 Generating a Unix-style Makefile
 Writing Makefile for FFI::Platypus
 Writing MYMETA.yml and MYMETA.json
    </pre> </dd> 
<dt>V</dt> 
<dd>When building platypus may hide some of the excessive output when probing and building, unless you set &quot;V&quot; to a true value.  <pre> % env V=1 perl Makefile.PL
 % make V=1
 ...
    </pre> </dd>
</dl> <h3>Coding Guidelines</h3>
<ul> <li>Do not hesitate to make code contribution. Making useful contributions is more important than following byzantine bureaucratic coding regulations. We can always tweak things later.</li> <li>Please make an effort to follow existing coding style when making pull requests.</li> <li>The intent of the &quot;FFI-Platypus&quot; team is to support the same versions of Perl that are supported by the Perl toolchain. As of this writing that means 5.16 and better. As such, please do not include any code that requires a newer version of Perl.</li>
</ul> <h3>Performance Testing</h3>
<p>As Mark Twain was fond of saying there are four types of lies: lies, damn lies, statistics and benchmarks. That being said, it can sometimes be helpful to compare the runtime performance of Platypus if you are making significant changes to the Platypus Core. For that I use `FFI-Performance`, which can be found in my GitHub repository here:</p>
<dl> 
<dt>&lt;https://github.com/Perl5-FFI/FFI-Performance&gt;</dt> 

</dl> <h3>System integrators</h3>
<p>This distribution uses Alien::FFI in fallback mode, meaning if the system doesn't provide &quot;pkg-config&quot; and &quot;libffi&quot; it will attempt to download &quot;libffi&quot; and build it from source. If you are including Platypus in a larger system (for example a Linux distribution) you only need to make sure to declare &quot;pkg-config&quot; or &quot;pkgconf&quot; and the development package for &quot;libffi&quot; as prereqs for this module.</p> <h2>SEE ALSO</h2> <h3>Extending Platypus</h3>
<dl> 
<dt>FFI::Platypus::Type</dt> 
<dd>Type definitions for Platypus.</dd> 
<dt>FFI::C</dt> 
<dd>Interface for defining structured data records for use with Platypus. It supports C &quot;struct&quot;, &quot;union&quot;, nested structures and arrays of all of those. It only supports passing these types by reference or pointer, so if you need to pass structured data by value see FFI::Platypus::Record below.</dd> 
<dt>FFI::Platypus::Record</dt> 
<dd>Interface for defining structured data records for use with Platypus. Included in the Platypus core. Supports pass by value which is uncommon in C, but frequently used in languages like Rust and Go. Consider using FFI::C instead if you don't need to pass by value.</dd> 
<dt>FFI::Platypus::API</dt> 
<dd>The custom types API for Platypus.</dd> 
<dt>FFI::Platypus::Memory</dt> 
<dd>Memory functions for FFI.</dd>
</dl> <h3>Languages</h3>
<dl> 
<dt>FFI::Platypus::Lang::C</dt> 
<dd>Documentation and tools for using Platypus with the C programming language</dd> 
<dt>FFI::Platypus::Lang::CPP</dt> 
<dd>Documentation and tools for using Platypus with the C++ programming language</dd> 
<dt>FFI::Platypus::Lang::Fortran</dt> 
<dd>Documentation and tools for using Platypus with Fortran</dd> 
<dt>FFI::Platypus::Lang::Go</dt> 
<dd>Documentation and tools for using Platypus with Go</dd> 
<dt>FFI::Platypus::Lang::Pascal</dt> 
<dd>Documentation and tools for using Platypus with Free Pascal</dd> 
<dt>FFI::Platypus::Lang::Rust</dt> 
<dd>Documentation and tools for using Platypus with the Rust programming language</dd> 
<dt>FFI::Platypus::Lang::ASM</dt> 
<dd>Documentation and tools for using Platypus with the Assembly</dd> 
<dt>FFI::Platypus::Lang::Win32</dt> 
<dd>Documentation and tools for using Platypus with the Win32 API.</dd> 
<dt>FFI::Platypus::Lang::Zig</dt> 
<dd>Documentation and tools for using Platypus with the Zig programming language</dd> 
<dt>Wasm and Wasm::Wasmtime</dt> 
<dd>Modules for writing WebAssembly bindings in Perl. This allows you to call functions written in any language supported by WebAssembly. These modules are also implemented using Platypus.</dd>
</dl> <h3>Other Tools Related Tools Useful for FFI</h3>
<dl> 
<dt>FFI::CheckLib</dt> 
<dd>Find dynamic libraries in a portable way.</dd> 
<dt>Convert::Binary::C</dt> 
<dd>A great interface for decoding C data structures, including &quot;struct&quot;s, &quot;enum&quot;s, &quot;#define&quot;s and more.</dd> 
<dt>pack and unpack</dt> 
<dd>Native to Perl functions that can be used to decode C &quot;struct&quot; types.</dd> 
<dt>C::Scan</dt> 
<dd>This module can extract constants and other useful objects from C header files that may be relevant to an FFI application. One downside is that its use may require development packages to be installed.</dd>
</dl> <h3>Other Foreign Function Interfaces</h3>
<dl> 
<dt>Affix</dt> 
<dd>A wrapper around infix &lt;https://github.com/sanko/infix&gt;, an FFI-focused just-in-time (JIT) compiler.</dd> 
<dt>NativeCall</dt> 
<dd>Promising interface to Platypus inspired by Raku.</dd> 
<dt>Win32::API</dt> 
<dd>Microsoft Windows specific FFI style interface.</dd> 
<dt>FFI</dt> 
<dd>Older, simpler, less featureful FFI. It used to be implemented using FSF's &quot;ffcall&quot;. Because &quot;ffcall&quot; has been unsupported for some time, I reimplemented this module using FFI::Platypus.</dd> 
<dt>C::DynaLib</dt> 
<dd>Another FFI for Perl that doesn't appear to have worked for a long time.</dd> 
<dt>C::Blocks</dt> 
<dd>Embed a tiny C compiler into your Perl scripts.</dd> 
<dt>P5NCI</dt> 
<dd>Yet another FFI like interface that does not appear to be supported or under development anymore.</dd>
</dl> <h3>Other</h3>
<dl> 
<dt>Alien::FFI</dt> 
<dd>Provides libffi for Platypus during its configuration and build stages.</dd>
</dl> <h2>ACKNOWLEDGMENTS</h2>
<p>In addition to the contributors mentioned below, I would like to acknowledge Brock Wilcox (AWWAIID) and Meredith Howard (MHOWARD) whose work on &quot;FFI::Sweet&quot; not only helped me get started with FFI but significantly influenced the design of Platypus.</p>
<p>Dan Book, who goes by Grinnz on IRC for answering user questions about FFI and Platypus.</p>
<p>In addition I'd like to thank Alessandro Ghedini (ALEXBIO) whose work on another Perl FFI library helped drive some of the development ideas for FFI::Platypus.</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Bakkiaraj Murugesan (bakkiaraj)</p>
<p>Dylan Cali (calid)</p>
<p>pipcet</p>
<p>Zaki Mughal (zmughal)</p>
<p>Fitz Elliott (felliott)</p>
<p>Vickenty Fesunov (vyf)</p>
<p>Gregor Herrmann (gregoa)</p>
<p>Shlomi Fish (shlomif)</p>
<p>Damyan Ivanov</p>
<p>Ilya Pavlov (Ilya33)</p>
<p>Petr Písař (ppisar)</p>
<p>Mohammad S Anwar (MANWAR)</p>
<p>Håkon Hægland (hakonhagland, HAKONH)</p>
<p>Meredith (merrilymeredith, MHOWARD)</p>
<p>Diab Jerius (DJERIUS)</p>
<p>Eric Brine (IKEGAMI)</p>
<p>szTheory</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Pete Houston (openstrike, HOUSTON)</p>
<p>Lukas Mai (MAUKE)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "FFI::Platypus::Type::Enum(3)"
name: "ffi-platypus-type-enum"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-type-enum/"
description: "FFI::Platypus::Type::Enum – Custom platypus type for dealing with C enumerated types"
---

<p>FFI::Platypus::Type::Enum – Custom platypus type for dealing with C enumerated types</p> <h2>VERSION</h2>
<p>version 0.06</p> <h2>SYNOPSIS</h2>
<p>C:</p><pre><code> enum {
   DEFAULT,
   BETTER,
   BEST = 12
 } foo_t;
 
 foo_t
 f(foo_t arg)
 {
   return foo_t;
 }</code></pre><p>Perl with strings:</p><pre><code> use FFI::Platypus 1.00;
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 1 );
 
 $ffi-&gt;load_custom_type('::Enum', 'foo_t',
   'default',
   'better',
   ['best' =&gt; 12],
 );
 
 $ffi-&gt;attach( f =&gt; ['foo_t'] =&gt; 'foo_t' );
 
 f("default") eq 'default';  # true
 f("default") eq 'better';   # false
 
 print f("default"), "\n";   # default
 print f("better"),  "\n";   # better
 print f("best"),    "\n";   # best</code></pre><p>Perl with constants:</p><pre><code> use FFI::Platypus 1.00;
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 1 );
 
 $ffi-&gt;load_custom_type('::Enum', 'foo_t',
   { rev =&gt; 'int', package =&gt; 'Foo', prefix =&gt; 'FOO_' },
   'default',
   'better',
   ['best' =&gt; 12],
 );
 
 $ffi-&gt;attach( f =&gt; ['foo_t'] =&gt; 'foo_t' );
 
 f(Foo::FOO_DEFAULT) == Foo::FOO_DEFAULT;   # true
 f(Foo::FOO_DEFAULT) == Foo::FOO_BETTER;    # false</code></pre><h2>DESCRIPTION</h2>
<p>This type plugin is a helper for making enumerated types. It makes the most sense to use this when you have an enumerated type with a small number of possible values. For a large set of enumerated values or constants, see FFI::Platypus::Constant.</p>
<p>This type plugin has two modes:</p>
<dl> 
<dt>string</dt> 
<dd>In string mode, string representations of the enum values are converted into the integer enum values when passed into C, and the enums are converted back into strings when coming from C back into Perl. You can also pass in the integer values.</dd> 
<dt>constant</dt> 
<dd>In constant mode, constants are defined in the specified package, and with the optional prefix. The string representation or integer constants can be passed into C, but the integer constants are returned from C back into Perl.</dd>
</dl>
<p>In both modes, if you attempt to pass in a value that isn't one of the possible enum values, an exception will be thrown.</p> <h2>OPTIONS</h2>
<p>The general form of the custom type load is:</p>

<pre> $ffi-&gt;load_custom_type('::Enum', $name, \%options, @values);
 $ffi-&gt;load_custom_type('::Enum', $name, @values);
</pre>
<p>The enumerated values are specified as a list of strings and array references.</p>
<dl> 
<dt>string</dt> 
<dd> <pre> $ffi-&gt;load_custom_type('::Enum', $name, $string1, $string2, ... );
    </pre> <p>For strings the constant value starts at zero (0) and increases by one for each possible value.</p> </dd> 
<dt>array reference</dt> 
<dd> <pre> $ffi-&gt;load_custom_type('::Enum', $name, [ $value_name, $value, %options ]);
 $ffi-&gt;load_custom_type('::Enum', $name, [ $value_name, %options ]);
    </pre> <p>You can use an array reference to include an explicit integer value, rather than using the implicit incremented value. You can also use the array reference for value options. If the value isn't included (that is if there are an odd number of values in the array reference), then the implicit incremented value will be used.</p> <p>Value options:</p> </dd>
</dl> <dl> 
<dt>alias</dt> 
<dd> <pre> $ffi-&gt;load_custom_type('::Enum, $name, [ $value_name, $value, alias =&gt; \@aliases ]);
 $ffi-&gt;load_custom_type('::Enum, $name, [ $value_name, alias =&gt; \@aliases ]);
    </pre> <p>The &quot;alias&quot; option lets you specify value aliases. For example, suppose you have an enum definition like:</p>  <pre> enum {
   FOO,
   BAR,
   BAZ=BAR,
   ABC,
   XYZ
 } foo_t;
    </pre> <p>The Perl definition would be:</p>  <pre> $ffi-&gt;load_custom_type('::Enum', 'foo_t',
   'foo',
   ['bar', alias =&gt; ['baz']],
   'abc',
   'xyz',
 );
    </pre> </dd>
</dl> 
<p>Type options may be passed in as a hash reference after the type name.</p>
<p>Type options:</p>
<dl> 
<dt>maps</dt> 
<dd> <pre> my @maps;
 $ffi-&gt;load_custom_type('::Enum', $name, { maps =&gt; \@maps }, ... );
 my($str,$int,$type) = @maps;
    </pre> <p>If set to an empty array reference, this will be filled with the string, integer and native type for the enum.</p> </dd> 
<dt>package</dt> 
<dd> <pre> $ffi-&gt;load_custom_type('::Enum', $name, { package =&gt; $package  }, ... );
 $ffi-&gt;load_custom_type('::Enum', $name, { package =&gt; \@package }, ... );  # version 0.05
    </pre> <p>This option specifies the Perl package where constants will be defined. If not specified, then no constants will be generated. Unless otherwise specified (see 'casing' below), the constants will be the upper case of the value names as per the usual convention.</p> <p>[version 0.05]</p> <p>As of version 0.05, you can specify multiple packages to create the constants via an array reference.</p> </dd> 
<dt>prefix</dt> 
<dd> <pre> $ffi-&gt;load_custom_type('::Enum', $name, { prefix =&gt; $prefix }, ... );
    </pre> <p>This specifies an optional prefix to give each constant. If not specified, then no prefix will be used.</p> </dd> 
<dt>rev</dt> 
<dd> <pre> $ffi-&gt;load_custom_type('::Enum', $name, { rev =&gt; 'int'     }, ... );
 $ffi-&gt;load_custom_type('::Enum', $name, { rev =&gt; 'str'     }, ... );
 $ffi-&gt;load_custom_type('::Enum', $name, { rev =&gt; 'dualvar' }, ... );  # version 0.05
    </pre> <p>This specifies what should be returned for C functions that return the enumerated type. For strings, use &quot;str&quot;, and for integer constants use &quot;int&quot;.</p> <p>(&quot;rev&quot; is short for &quot;reverse&quot;)</p> <p>[version 0.05]</p> <p>As of version 0.05, dualvar can be specified to return a string/integer dualvar.</p> </dd> 
<dt>type</dt> 
<dd> <pre> $ffi-&gt;load_custom_type('::Enum', $name, { type =&gt; $type }, ... );
    </pre> <p>This specifies the integer type that should be used for the enumerated type. The default is to use &quot;enum&quot; for types that only have positive possible values and &quot;senum&quot; for types that have possible negative values. (Note that on some platforms these two types may actually be the same).</p> <p>You can also use other integer types, which is useful if the enum is only used to define constants, and the values are stored in a type smaller than the default for &quot;enum&quot; or &quot;senum&quot;. For example:</p> <p>C:</p>  <pre> enum {
   DEFAULT,
   BETTER,
   BEST = 12
 } foo_enum;
 typedef uint8_t foo_t;
 
 /*
  * you are expected to use the constants from foo_enum,
  * but the signature actually uses a uint8_t
  */
 void f(foo_t);
    </pre> <p>Perl:</p>  <pre> $ffi-&gt;load_custom_type('::Enum', 'foo_t',
   { type =&gt; 'uint8' },
   'default',
   'better',
   [best =&gt; 12],
 );
 $ffi-&gt;attach( f =&gt; [ 'foo_t' ] =&gt; 'void' );
    </pre> </dd> 
<dt>casing</dt> 
<dd>[version 0.06]  <pre> $ffi-&gt;load_custom_type('::Enum', $name, { casing =&gt; 'upper' }, ... );
 $ffi-&gt;load_custom_type('::Enum', $name, { casing =&gt; 'keep'  }, ... );
    </pre> <p>When in constant mode, all constant names are by default generated in uppercase as is conventional. However, some libraries will on occasion define constant names in mixed case. For these cases, the &quot;casing&quot; option, added in version 0.06, can be set to &quot;keep&quot; to prevent the names from being modified. The only other allowed value is &quot;upper&quot;, which is the default.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::Platypus</dt> 
 
<dt>FFI::C</dt> 

</dl> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>José Joaquín Atria (JJATRIA)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

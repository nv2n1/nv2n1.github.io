---
title: "FFI::C(3)"
name: "ffi-c"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-c/"
description: "FFI::C – C data types for FFI"
---

<p>FFI::C – C data types for FFI</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>SYNOPSIS</h2>
<p>In C:</p><pre><code> #include &lt;stdint.h&gt;
 
 typedef struct {
   uint8_t red;
   uint8_t green;
   uint8_t blue;
 } color_value_t;
 
 typedef struct {
   char name[22];
   color_value_t value;
 } named_color_t;
 
 typedef named_color_t array_named_color_t[4];
 
 typedef union {
   uint8_t  u8;
   uint16_t u16;
   uint32_t u32;
   uint64_t u64;
 } anyint_t;</code></pre><p>In Perl:</p><pre><code> use FFI::C;
 
 package ColorValue {
   FFI::C-&gt;struct([
     red   =&gt; 'uint8',
     green =&gt; 'uint8',
     blue  =&gt; 'uint8',
   ]);
 }
 
 package NamedColor {
   FFI::C-&gt;struct([
     name  =&gt; 'string(22)',
     value =&gt; 'color_value_t',
   ]);
 }
 
 package ArrayNamedColor {
   FFI::C-&gt;array(['named_color_t' =&gt; 4]);
 };
 
 my $array = ArrayNamedColor-&gt;new([
   { name =&gt; "red",    value =&gt; { red   =&gt; 255 } },
   { name =&gt; "green",  value =&gt; { green =&gt; 255 } },
   { name =&gt; "blue",   value =&gt; { blue  =&gt; 255 } },
   { name =&gt; "purple", value =&gt; { red   =&gt; 255,
                                  blue  =&gt; 255 } },
 ]);
 
 # dim each color by 1/2
 foreach my $color (@$array)
 {
   $color-&gt;value-&gt;red  ( $color-&gt;value-&gt;red   / 2 );
   $color-&gt;value-&gt;green( $color-&gt;value-&gt;green / 2 );
   $color-&gt;value-&gt;blue ( $color-&gt;value-&gt;blue  / 2 );
 }
 
 # print out the colors
 foreach my $color (@$array)
 {
   printf "%s [%02x %02x %02x]\n",
     $color-&gt;name,
     $color-&gt;value-&gt;red,
     $color-&gt;value-&gt;green,
     $color-&gt;value-&gt;blue;
 }
 
 package AnyInt {
   FFI::C-&gt;union([
     u8  =&gt; 'uint8',
     u16 =&gt; 'uint16',
     u32 =&gt; 'uint32',
     u64 =&gt; 'uint64',
   ]);
 }
 
 my $int = AnyInt-&gt;new({ u8 =&gt; 42 });
 print $int-&gt;u32;</code></pre><h2>DESCRIPTION</h2>
<p>This distribution provides tools for building classes to interface for common C data types. Arrays, &quot;struct&quot;, &quot;union&quot; and nested types based on those are supported.</p>
<p>Core FFI::Platypus also provides FFI::Platypus::Record for manipulating and passing structured data. Typically you want to use FFI::C instead, the main exception is when you need to pass structured data by value instead of by reference.</p>
<p>To work with C APIs that work with C file pointers you can use FFI::C::File and FFI::C::PosixFile. For C APIs that expose the POSIX &quot;stat&quot; structure use FFI::C::Stat.</p> <h2>METHODS</h2> <h3>ffi</h3>
<pre> FFI::C-&gt;ffi($ffi);
 my $ffi = FFI::C-&gt;ffi;
</pre>
<p>Get or set the FFI::Platypus instance used for the current Perl file (&quot;.pl&quot; or &quot;.pm&quot;).</p>
<p>By default a new Platypus instance is created the on the first call to &quot;ffi&quot;, or when a new type is created with &quot;struct&quot;, &quot;union&quot; or &quot;array&quot; below, so if you want to use your own Platypus instance make sure that you set it as soon as possible.</p>
<p>The Platypus instance is file scoped because scoping on just one package doesn't make sense if you are defining multiple types in one file since each type must be in its own package. It also doesn't make sense to make the Platypus instance global, because different distributions would conflict.</p> <h3>struct</h3>
<pre> FFI::C-&gt;struct($name, \@members);
 FFI::C-&gt;struct(\@members);
</pre>
<p>Generate a new FFI::C::Struct class with the given @members into the calling package. (@members should be a list of name/type pairs). You may optionally give a $name which will be used for the FFI::Platypus type name for the generated class. If you do not specify a $name, a C style name will be generated from the last segment in the calling package name by converting to snake case and appending a &quot;_t&quot; to the end.</p>
<p>As an example, given:</p>

<pre> package MyLibrary::FooBar {
   FFI::C-&gt;struct([
     a =&gt; 'uint8',
     b =&gt; 'float',
   ]);
 };
</pre>
<p>You can use &quot;MyLibrary::FooBar&quot; via the file scoped FFI::Platypus instance using the type &quot;foo_bar_t&quot;.</p>

<pre> my $foobar = MyLibrary::FooBar-&gt;new({ a =&gt; 1, b =&gt; 3.14 });
 $ffi-&gt;function( my_library_func =&gt; [ 'foo_bar_t' ] =&gt; 'void' )-&gt;call($foobar);
</pre> <h3>union</h3>
<pre> FFI::C-&gt;union($name, \@members);
 FFI::C-&gt;union(\@members);
</pre>
<p>This works exactly like the &quot;struct&quot; method above, except a FFI::C::Union class is generated instead.</p> <h3>array</h3>
<pre> FFI::C-&gt;array($name, [$type, $count]);
 FFI::C-&gt;array($name, [$type]);
 FFI::C-&gt;array([$type, $count]);
 FFI::C-&gt;array([$type]);
</pre>
<p>This is similar to &quot;struct&quot; and &quot;union&quot; above, except FFI::C::Array is generated. For an array you give it the member type and the element count. The element count is optional for variable length arrays, but keep in mind that when you create such an array you do need to provide a size.</p> <h3>enum</h3>
<pre> FFI::C-&gt;enum($name, \@values, \%config);
 FFI::C-&gt;enum(\@values, \%config);
 FFI::C-&gt;enum(\@values, \%config);
 FFI::C-&gt;enum(\@values);
</pre>
<p>Defines an enum. The @values and %config are passed to FFI::Platypus::Type::Enum, except the constants are exported to the calling package by default.</p> <h2>EXAMPLES</h2> <h3>unix time struct</h3>
<pre> use FFI::Platypus 1.00;
 use FFI::C;
 
 my $ffi = FFI::Platypus-&gt;new(
   api =&gt; 1,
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
 
 # now we can actually use our My::UnixTime class
 my $time = Unix::TimeStruct-&gt;localtime;
 printf &quot;time is %d:%d:%d %s\n&quot;,
   $time-&gt;tm_hour,
   $time-&gt;tm_min,
   $time-&gt;tm_sec,
   $time-&gt;tm_zone;
</pre> <h2>CAVEATS</h2>
<p>FFI::C objects must be passed into C via FFI::Platypus by pointers. So-called &quot;pass-by-value&quot; is not and will not be supported. For &quot;pass-by-value&quot; record types, you should instead use FFI::Platypus::Record.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::C</dt> 
 
<dt>FFI::C::Array</dt> 
 
<dt>FFI::C::ArrayDef</dt> 
 
<dt>FFI::C::Def</dt> 
 
<dt>FFI::C::File</dt> 
 
<dt>FFI::C::PosixFile</dt> 
 
<dt>FFI::C::Struct</dt> 
 
<dt>FFI::C::StructDef</dt> 
 
<dt>FFI::C::Union</dt> 
 
<dt>FFI::C::UnionDef</dt> 
 
<dt>FFI::C::Util</dt> 
 
<dt>FFI::Platypus::Record</dt> 

</dl> <h2>AUTHOR</h2>
<p>Graham Ollis &lt;plicease@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

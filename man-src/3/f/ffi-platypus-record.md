---
title: "FFI::Platypus::Record(3)"
name: "ffi-platypus-record"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-record/"
description: "FFI::Platypus::Record – FFI support for structured records data"
---

<p>FFI::Platypus::Record – FFI support for structured records data</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<p>C:</p><pre><code> struct my_person {
   int         age;
   const char  title[3];
   const char *name
 };
 
 void process_person(struct my_person *person)
 {
   /* ... */
 }</code></pre><p>Perl:</p><pre><code> package MyPerson;
 
 use FFI::Platypus::Record;
 
 record_layout_1(
   'int'       =&gt; 'age',
   'string(3)' =&gt; 'title',
   'string rw' =&gt; 'name',
 );
 
 package main;
 
 use FFI::Platypus 2.00;
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
 $ffi-&gt;lib("myperson.so");
 $ffi-&gt;type("record(MyPerson)" =&gt; 'MyPerson');
 
 my $person = MyPerson-&gt;new(
   age   =&gt; 40,
   title =&gt; "Mr.",
   name  =&gt; "John Smith",
 );
 
 $ffi-&gt;attach( process_person =&gt; [ 'MyPerson*' ] =&gt; 'void' );
 
 process_person($person);
 
 $person-&gt;age($person-&gt;age + 1); # another year older
 
 process_person($person);</code></pre><h2>DESCRIPTION</h2>
<p>[version 0.21]</p>
<p>This module provides a mechanism for building classes that can be used to mange structured data records (known as C as &quot;structs&quot; and in some languages as &quot;records&quot;). A structured record is a series of bytes that have structure understood by the C or other foreign language library that you are interfacing with. It is designed for use with FFI and FFI::Platypus, though it may have other applications.</p>
<p>Before you get to deep into using this class you should also consider the FFI::C, which provides some overlapping functionality. Briefly, it comes down to this:</p>
<p>(The tl;dr is: use this class when you need to pass by value (since FFI::C does not support pass by value) and use FFI::C in all other circumstances).</p>
<dl> 
<dt>FFI::Platypus::Record</dt> 
<dd>Supports:</dd>
</dl> <dl> 
<dt>C pointers to &quot;struct&quot; types</dt> 
 
<dt>Passing C &quot;struct&quot;s by-value.</dt> 

</dl> <p>Does not support:</p>
<dl> 
<dt>C &quot;union&quot; types.</dt> 
 
<dt>C arrays of &quot;struct&quot; and &quot;union&quot; types.</dt> 

</dl> 
<dl> 
<dt>FFI::C</dt> 
<dd>Supports:</dd>
</dl> <dl> 
<dt>C &quot;struct&quot; and&quot;union&quot; types</dt> 
 
<dt>C arrays of &quot;struct&quot; and &quot;union&quot; types.</dt> 

</dl> <p>Does not support:</p>
<dl> 
<dt>Passing C &quot;struct&quot;s by-value.</dt> 

</dl> <p>String members are as of this writing a TODO for FFI::C, but should be coming soon!</p> <h2>FUNCTIONS</h2> <h3>record_layout_1</h3>
<pre> record_layout_1($ffi, $type =&gt; $name, ... );
 record_layout_1(\@ffi_args, $type =&gt; $name, ... );
 record_layout_1($type =&gt; $name, ... );
</pre>
<p>Define the layout of the record. You may optionally provide an instance of FFI::Platypus as the first argument in order to use its type aliases. Alternatively you may provide constructor arguments that will be passed to the internal platypus instance. Thus this is the same:</p>

<pre> my $ffi = FFI::Platypus-&gt;new( lang =&gt; 'Rust', api =&gt; 2 );
 record_layout_1( $ffi, ... );
 # same as:
 record_layout_1( [ lang =&gt; 'Rust' ], ... );
</pre>
<p>and this is the same:</p>

<pre> my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
 record_layout_1( $ffi, ... );
 # same as:
 record_layout_1( ... );
</pre>
<p>Then you provide members as type/name pairs.</p>
<p>For each member you declare, &quot;record_layout_1&quot; will create an accessor which can be used to read and write its value. For example imagine a class &quot;Foo&quot;:</p>

<pre> package Foo;
 
 use FFI::Platypus::Record;
 
 record_layout_1(
   int          =&gt; 'bar',  #  int bar;
   'string(10)' =&gt; 'baz',  #  char baz[10];
 );
</pre>
<p>You can get and set its fields with like named &quot;bar&quot; and &quot;baz&quot; accessors:</p>

<pre> my $foo = Foo-&gt;new;
 
 $foo-&gt;bar(22);
 my $value = $foo-&gt;bar;
 
 $foo-&gt;baz(&quot;grimlock\0\0&quot;); # should be 10 characters long
 my $string_value = $foo-&gt;baz; # includes the trailing \0\0
</pre>
<p>You can also pass initial values in to the constructor, either passing as a list of key value pairs or by passing a hash reference:</p>

<pre> $foo = Foo-&gt;new(
   bar =&gt; 22,
   baz =&gt; &quot;grimlock\0\0&quot;,
 );
 
 # same as:
 
 $foo = Foo-&gt;new( {
   bar =&gt; 22,
   baz =&gt; &quot;grimlock\0\0&quot;,
 } );
</pre>
<p>If there are members of a record that you need to account for in terms of size and alignment, but do not want to have an accessor for, you can use &quot;:&quot; as a place holder for its name:</p>

<pre> record_layout_1(
   'int'        =&gt; ':',
   'string(10)' =&gt; 'baz',
 );
</pre>
<p><i>strings</i></p>
<p>So far I've shown fixed length strings. These are declared with the word &quot;string&quot; followed by the length of the string in parentheticals. Fixed length strings are included inside the record itself and do not need to be allocated or deallocated separately from the record. Variable length strings must be allocated on the heap, and thus require a sense of &quot;ownership&quot;, that is whomever allocates variable length strings should be responsible for also free'ing them. To handle this, you can add a &quot;ro&quot; or &quot;rw&quot; trait to a string field. The default is &quot;ro&quot;, means that you can get, but not set its value:</p>

<pre> package Foo;
 
 record_layout_1(
   'string ro' =&gt; 'bar',  # same type as 'string' and 'string_ro'
 );
 
 package main;
 
 my $foo = Foo-&gt;new;
 
 my $string = $foo-&gt;bar;  # GOOD
 $foo-&gt;bar(&quot;starscream&quot;); # BAD
</pre>
<p>If you specify a field is &quot;rw&quot;, then you can set its value:</p>

<pre> package Foo;
 
 record_layout_1(
   'string rw' =&gt; 'bar',  # same type as 'string_rw'
 );
 
 package main;
 
 my $foo = Foo-&gt;new;
 
 my $string = $foo-&gt;bar;  # GOOD
 $foo-&gt;bar(&quot;starscream&quot;); # GOOD
</pre>
<p>Any string value that is pointed to by the record will be free'd when it falls out of scope, so you must be very careful that any &quot;string rw&quot; fields are not set or modified by C code. You should also take care not to copy any record that has a &quot;rw&quot; string in it because its values will be free'd twice!</p>

<pre> use Clone qw( clone );
 
 my $foo2 = clone $foo;  # BAD  bar will be free'd twice
</pre>
<p><i>arrays</i></p>
<p>Arrays of integer, floating points and opaque pointers are supported.</p>

<pre> package Foo;
 
 record_layout_1(
   'int[10]' =&gt; 'bar',
 );
 
 my $foo = Foo-&gt;new;
 
 $foo-&gt;bar([1,2,3,4,5,6,7,8,9,10]); # sets the values for the array
 my $list = $foo-&gt;bar;  # returns a list reference
 
 $foo-&gt;bar(5, -6); # sets the 5th element in the array to -6
 my $item = $foo-&gt;bar(5); gets the 5th element in the array
</pre> <h3>record_layout</h3>
<pre> record_layout($ffi, $type =&gt; $name, ... );
 record_layout(\@ffi_args, $type =&gt; $name, ... );
 record_layout($type =&gt; $name, ... );
</pre>
<p>This function works like &quot;record_layout&quot; except that &quot;api =&gt; 0&quot; is used instead of &quot;api =&gt; 1&quot;. All new code should use &quot;record_layout_1&quot; instead.</p> <h2>CAVEATS</h2>
<p>These useful features (and probably more) are missing, and unlikely to be added.</p>
<dl> 
<dt>Unions</dt> 
 
<dt>Nested records</dt> 

</dl>
<p>If you need these features, consider using FFI::C instead.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::Platypus</dt> 
<dd>The main platypus documentation.</dd> 
<dt>FFI::C</dt> 
<dd>Another interface for constructing structured data. It includes support for &quot;union&quot; and array types (which this module does not), but lacks support for passing records by-value.</dd> 
<dt>FFI::Platypus::Record::TieArray</dt> 
<dd>Tied array interface for record array members.</dd> 
<dt>Convert::Binary::C</dt> 
<dd>Another method for constructing and dissecting structured data records.</dd> 
<dt>pack and unpack</dt> 
<dd>Built-in Perl functions for constructing and dissecting structured data records.</dd>
</dl> <h2>AUTHOR</h2>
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

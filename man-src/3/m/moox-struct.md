---
title: "MooX::Struct(3)"
name: "moox-struct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-struct/"
description: "MooX::Struct – make simple lightweight record-like structures that make sounds like cows"
---

<p>MooX::Struct – make simple lightweight record-like structures that make sounds like cows</p> <h2>SYNOPSIS</h2>
<pre><code> use MooX::Struct
    Point   =&gt; [ 'x', 'y' ],
    Point3D =&gt; [ -extends =&gt; ['Point'], 'z' ],
 ;
 
 my $origin = Point3D-&gt;new( x =&gt; 0, y =&gt; 0, z =&gt; 0 );
 
 # or...
 my $origin = Point3D[ 0, 0, 0 ];</code></pre><h2>DESCRIPTION</h2>
<p>MooX::Struct allows you to create cheap struct-like classes for your data using Moo.</p>
<p>While similar in spirit to MooseX::Struct and Class::Struct, MooX::Struct has a somewhat different usage pattern. Rather than providing you with a &quot;struct&quot; keyword which can be used to define structs, you define all the structs as part of the &quot;use&quot; statement. This means they happen at compile time.</p>
<p>A struct is just an &quot;anonymous&quot; Moo class. MooX::Struct creates this class for you, and installs a lexical alias for it in your namespace. Thus your module can create a &quot;Point3D&quot; struct, and some other module can too, and they won't interfere with each other. All struct classes inherit from MooX::Struct.</p>
<p>Arguments for MooX::Struct are key-value pairs, where keys are the struct names, and values are arrayrefs.</p>

<pre> use MooX::Struct
    Person   =&gt; [qw/ name address /],
    Company  =&gt; [qw/ name address registration_number /];
</pre>
<p>The elements in the array are the attributes for the struct (which will be created as read-only attributes), however certain array elements are treated specially.</p>
<ul> <li>As per the example in the &quot;SYNOPSIS&quot;, &quot;-extends&quot; introduces a list of parent classes for the struct. If not specified, then classes inherit from MooX::Struct itself. <p>Structs can inherit from other structs, or from normal classes. If inheriting from another struct, then you <i>must</i> define both in the same &quot;use&quot; statement. Inheriting from a non-struct class is discouraged.</p>  <pre> # Not like this.
 use MooX::Struct Point   =&gt; [ 'x', 'y' ];
 use MooX::Struct Point3D =&gt; [ -extends =&gt; ['Point'], 'z' ];
 
 # Like this.
 use MooX::Struct
    Point   =&gt; [ 'x', 'y' ],
    Point3D =&gt; [ -extends =&gt; ['Point'], 'z' ],
 ;
    </pre> </li> <li>Similarly &quot;-with&quot; consumes a list of roles.</li> <li>If an attribute name is followed by a coderef, this is installed as a method instead.  <pre> use MooX::Struct
    Person =&gt; [
       qw( name age sex ),
       greet =&gt; sub {
          my $self = shift;
          CORE::say &quot;Hello &quot;, $self-&gt;name;
       },
    ];
    </pre> <p>But if you're defining methods for your structs, then you've possibly missed the point of them.</p> </li> <li>If an attribute name is followed by an arrayref, these are used to set the options for the attribute. For example:  <pre> use MooX::Struct
    Person  =&gt; [ name =&gt; [ is =&gt; 'ro', required =&gt; 1 ] ];
    </pre> <p>Using the &quot;init_arg&quot; option would probably break stuff. Don't do that.</p> </li> <li>Attribute names may be &quot;decorated&quot; with prefix and postfix &quot;sigils&quot;. The prefix sigils of &quot;@&quot; and &quot;%&quot; specify that the attribute isa arrayref or hashref respectively. (Blessed arrayrefs and hashrefs are accepted; as are objects which overload &quot;@{}&quot; and &quot;%{}&quot;.) The prefix sigil &quot;$&quot; specifies that the attribute value must not be an unblessed arrayref or hashref. The prefix sigil &quot;+&quot; indicates the attribute is a number, and provides a default value of 0, unless the attribute is required. The postfix sigil &quot;!&quot; specifies that the attribute is required.  <pre> use MooX::Struct
    Person  =&gt; [qw( $name! @children )];
 Person-&gt;new();         # dies, name is required
 Person-&gt;new(           # dies, children should be arrayref
    name     =&gt; 'Bob',
    children =&gt; 2,
 );
    </pre> </li>
</ul>
<p>Prior to the key-value list, some additional flags can be given. These begin with hyphens. The flag &quot;-rw&quot; indicates that attributes should be read-write rather than read-only.</p>

<pre> use MooX::Struct -rw,
    Person =&gt; [
       qw( name age sex ),
       greet =&gt; sub {
          my $self = shift;
          CORE::say &quot;Hello &quot;, $self-&gt;name;
       },
    ];
</pre>
<p>The &quot;-retain&quot; flag can be used to indicate that MooX::Struct should <b>not</b> use namespace::clean to enforce lexicalness on your struct class aliases.</p>
<p>Flags &quot;-trace&quot; and &quot;-deparse&quot; may be of use debugging.</p> <h3>Instantiating Structs</h3>
<p>There are two supported methods of instatiating structs. You can use a traditional class-like constructor with named parameters:</p>

<pre> my $point = Point-&gt;new( x =&gt; 1, y =&gt; 2 );
</pre>
<p>Or you can use the abbreviated syntax with positional parameters:</p>

<pre> my $point = Point[ 1, 2 ];
</pre>
<p>If you know about Moo and peek around in the source code for this module, then I'm sure you can figure out additional ways to instantiate them, but the above are the only supported two.</p>
<p>When inheritance or roles have been used, it might not always be clear what order the positional parameters come in (though see the documentation for the &quot;FIELDS&quot; below), so the traditional class-like style may be preferred.</p> <h3>Methods</h3>
<p>Structs are objects and thus have methods. You can define your own methods as described above. MooX::Struct's built-in methods will always obey the convention of being in ALL CAPS (except in the case of &quot;_data_printer&quot;). By using lower-case letters to name your own methods, you can avoid naming collisions.</p>
<p>The following methods are currently defined. Additionally all the standard Perl (&quot;isa&quot;, &quot;can&quot;, etc) and Moo (&quot;new&quot;, &quot;does&quot;, etc) methods are available.</p>
<dl> 
<dt>&quot;OBJECT_ID&quot;</dt> 
<dd>Returns a unique identifier for the object. <p>May only be called as an instance method.</p> </dd> 
<dt>&quot;FIELDS&quot;</dt> 
<dd>Returns a list of fields associated with the object. For the &quot;Point3D&quot; struct in the SYNPOSIS, this would be 'x', 'y', 'z'. <p>The order the fields are returned in is equal to the order they must be supplied for the positional constructor.</p> <p>Attributes inherited from roles, or from non-struct base classes are not included in &quot;FIELDS&quot;, and thus cannot be used in the positional constructor.</p> <p>May be called as an instance or class method.</p> </dd> 
<dt>&quot;TYPE&quot;</dt> 
<dd>Returns the type name of the struct, e.g. 'Point3D'. <p>May be called as an instance or class method.</p> </dd> 
<dt>&quot;CLASSNAME&quot;</dt> 
<dd>Returns the internally used package name for the struct, e.g. 'MooX::Struct::__ANON__::0007'. Pretty rare you'd want to see this. <p>May be called as an instance or class method.</p> </dd> 
<dt>&quot;TYPE_TINY&quot;</dt> 
<dd>Returns a Type::Tiny type constraint corresponding to the CLASSNAME, suitable for a Moose/Moo &quot;isa&quot;.  <pre> package Foo {
   use Moo;
   use MooX::Struct Bar =&gt; [qw( $name )];
   
   has left_bar  =&gt; (is =&gt; 'rw', isa =&gt; Bar-&gt;TYPE_TINY, coerce =&gt; 1);
   has right_bar =&gt; (is =&gt; 'rw', isa =&gt; Bar-&gt;TYPE_TINY, coerce =&gt; 1);
   
   ...;
 }
    </pre> <p>May be called as an instance or class method.</p> </dd> 
<dt>&quot;TO_HASH&quot;</dt> 
<dd>Returns a reference to an unblessed hash where the object's fields are the keys and the object's values are the hash values. <p>May only be called as an instance method.</p> </dd> 
<dt>&quot;TO_ARRAY&quot;</dt> 
<dd>Returns a reference to an unblessed array where the object's values are the array items, in the same order as listed by &quot;FIELDS&quot;. <p>May only be called as an instance method.</p> </dd> 
<dt>&quot;TO_STRING&quot;</dt> 
<dd>Joins &quot;TO_ARRAY&quot; with whitespace. This is not necessarily a brilliant stringification, but easy enough to overload:  <pre> use MooX::Struct
    Point =&gt; [
       qw( x y ),
       TO_STRING =&gt; sub {
          sprintf &quot;(%d, %d)&quot;), $_[0]-&gt;x, $_[0]-&gt;y;
       },
    ]
 ;
    </pre> <p>May only be called as an instance method.</p> </dd> 
<dt>&quot;CLONE&quot;</dt> 
<dd>Creates a shallow clone of the object. <p>May only be called as an instance method.</p> </dd> 
<dt>&quot;EXTEND&quot;</dt> 
<dd>An exverimental feature. <p>Extend a class or object with additional attributes, methods, etc. This method takes almost all the same arguments as &quot;use MooX::Struct&quot;, albeit with some slight differences.</p>  <pre> use MooX::Struct Point =&gt; [qw/ +x +y /];
 my $point = Point[2, 3];
 $point-&gt;EXTEND(-rw, q/+z/);  # extend an object
 $point-&gt;can('z');   # true
 
 my $new_class = Point-&gt;EXTEND('+z');  # extend a class
 my $point_3d  = $new_class-&gt;new( x =&gt; 1, y =&gt; 2, z =&gt; 3 );
 $point_3d-&gt;TYPE;  # Point !
 
 my $point_4d = $new_class-&gt;EXTEND(\&quot;Point4D&quot;, '+t');
 $point_4d-&gt;TYPE;  # Point4D
 
 my $origin = Point[]-&gt;EXTEND(-with =&gt; [qw/ Math::Role::Origin /]);
    </pre> <p>This feature has been included mostly because it's easy to implement on top of the existing code for processing &quot;use MooX::Struct&quot;. Some subsets of this functionality are sane, such as the ability to add traits to an object. Others (like the ability to add a new uninitialized, read-only attribute to an existing object) are less sensible.</p> <p>May be called as an instance or class method.</p> </dd> 
<dt>&quot;BUILDARGS&quot;</dt> 
<dd>Moo internal fu.</dd> 
<dt>&quot;_data_printer&quot;</dt> 
<dd>Automatic pretty printing with Data::Printer.  <pre> use Data::Printer;
 use MooX::Struct Point =&gt; [qw/ +x +y /];
 my $origin = Point[];
 p $origin;
    </pre> <p>Use Data::Printer 0.36 or above please.</p> </dd>
</dl>
<p>With the exception of &quot;FIELDS&quot; and &quot;TYPE&quot;, any of these can be overridden using the standard way of specifying methods for structs.</p> <h3>Overloading</h3>
<p>MooX::Struct overloads stringification and array dereferencing. Objects always evaluate to true in a boolean context. (Even if they stringify to the empty string.)</p> <h2>CAVEATS</h2>
<p>Because you only get an alias for the struct class, you need to be careful with some idioms:</p>

<pre>   my $point = Point3D-&gt;new(x =&gt; 1, y =&gt; 2, z =&gt; 3);
   $point-&gt;isa(&quot;Point3D&quot;);   # false!
   $point-&gt;isa( Point3D );   # true
   my %args  = (...);
   my $class = exists $args{z} ? &quot;Point3D&quot; : &quot;Point&quot;;  # wrong!
   $class-&gt;new(%args);
   
   my $class = exists $args{z} ?  Point3D  :  Point ;  # right
   $class-&gt;new(%args);
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=MooX-Struct&gt;.</p> <h2>SEE ALSO</h2>
<p>Moo, MooX::Struct::Util, MooseX::Struct, Class::Struct.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012-2013, 2017-2018 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

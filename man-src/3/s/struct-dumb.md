---
title: "Struct::Dumb(3)"
name: "struct-dumb"
section: "3"
letter: "s"
url: "/docs/linux/man/3-struct-dumb/"
description: "\"Struct::Dumb\" – make simple lightweight record-like structures"
---

<p>&quot;Struct::Dumb&quot; – make simple lightweight record-like structures</p> <h2>SYNOPSIS</h2>
<pre><code>   use Struct::Dumb;
   struct Point =&gt; [qw( x y )];
   my $point = Point(10, 20);
   printf "Point is at (%d, %d)\n", $point-&gt;x, $point-&gt;y;
   $point-&gt;y = 30;
   printf "Point is now at (%d, %d)\n", $point-&gt;x, $point-&gt;y;
   struct Point3D =&gt; [qw( x y z )], named_constructor =&gt; 1;
   my $point3d = Point3D( z =&gt; 12, x =&gt; 100, y =&gt; 50 );
   printf "Point3d's height is %d\n", $point3d-&gt;z;
   struct Point3D =&gt; [qw( x y z )], predicate =&gt; "is_Point3D";
   my $point3d = Point3D( 1, 2, 3 );
   printf "This is a Point3D\n" if is_Point3D( $point3d );
   use Struct::Dumb qw( -named_constructors )
   struct Point3D =&gt; [qw( x y z )];
   my $point3d = Point3D( x =&gt; 100, z =&gt; 12, y =&gt; 50 );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Struct::Dumb&quot; creates record-like structure types, similar to the &quot;struct&quot; keyword in C, C++ or C#, or &quot;Record&quot; in Pascal. An invocation of this module will create a construction function which returns new object references with the given field values. These references all respond to lvalue methods that access or modify the values stored.</p>
<p>It's specifically and intentionally not meant to be an object class. You cannot subclass it. You cannot provide additional methods. You cannot apply roles or mixins or metaclasses or traits or antlers or whatever else is in fashion this week.</p>
<p>On the other hand, it is tiny, creates cheap lightweight array-backed structures, uses nothing outside of core. It's intended simply to be a slightly nicer way to store data structures, where otherwise you might be tempted to abuse a hash, complete with the risk of typoing key names. The constructor will &quot;croak&quot; if passed the wrong number of arguments, as will attempts to refer to fields that don't exist. Accessor-mutators will &quot;croak&quot; if invoked with arguments. (This helps detect likely bugs such as accidentally passing in the new value as an argument, or attempting to invoke a stored &quot;CODE&quot; reference by passing argument values directly to the accessor.)</p>

<pre>   $ perl -E 'use Struct::Dumb; struct Point =&gt; [qw( x y )]; Point(30)'
   usage: main::Point($x, $y) at -e line 1
   $ perl -E 'use Struct::Dumb; struct Point =&gt; [qw( x y )]; Point(10,20)-&gt;z'
   main::Point does not have a 'z' field at -e line 1
   $ perl -E 'use Struct::Dumb; struct Point =&gt; [qw( x y )]; Point(1,2)-&gt;x(3)'
   main::Point-&gt;x invoked with arguments at -e line 1.
</pre>
<p>Objects in this class are (currently) backed by an ARRAY reference store, though this is an internal implementation detail and should not be relied on by using code. Attempting to dereference the object as an ARRAY will throw an exception.</p>
<p><i>Note</i>: That on development perls that support &quot;use feature 'class'&quot;, this is used instead of a blessed ARRAY reference. This implementation choice should be transparent to the end-user, as all the same features are supported.</p> <h3>CONSTRUCTOR FORMS</h3>
<p>The &quot;struct&quot; and &quot;readonly_struct&quot; declarations create two different kinds of constructor function, depending on the setting of the &quot;named_constructor&quot; option. When false, the constructor takes positional values in the same order as the fields were declared. When true, the constructor takes a key/value pair list in no particular order, giving the value of each named field.</p>
<p>This option can be specified to the &quot;struct&quot; and &quot;readonly_struct&quot; functions. It defaults to false, but it can be set on a per-package basis to default true by supplying the &quot;-named_constructors&quot; option on the &quot;use&quot; statement.</p>
<p>When using named constructors, individual fields may be declared as being optional. By preceeding the field name with a &quot;?&quot; character, the constructor is instructed not to complain if a named parameter is not given for that field; instead it will be set to &quot;undef&quot;.</p>

<pre>   struct Person =&gt; [qw( name age ?address )],
      named_constructor =&gt; 1;
   my $bob = Person( name =&gt; &quot;Bob&quot;, age =&gt; 20 );
   # This is valid because 'address' is marked as optional
</pre> <h2>FUNCTIONS</h2> <h3>struct</h3>
<pre>   struct $name =&gt; [ @fieldnames ],
      named_constructor =&gt; (1|0),
      predicate         =&gt; &quot;is_$name&quot;;
</pre>
<p>Creates a new structure type. This exports a new function of the type's name into the caller's namespace. Invoking this function returns a new instance of a type that implements those field names, as accessors and mutators for the fields.</p>
<p>Takes the following options:</p>
<dl> 
<dt>named_constructor =&gt; BOOL</dt> 
<dd>Determines whether the structure will take positional or named arguments.</dd> 
<dt>predicate =&gt; STR</dt> 
<dd>If defined, gives the name of a second function to export to the caller's namespace. This function will be a type test predicate; that is, a function that takes a single argmuent, and returns true if-and-only-if that argument is an instance of this structure type.</dd>
</dl> <h3>readonly_struct</h3>
<pre>   readonly_struct $name =&gt; [ @fieldnames ],
      ...
</pre>
<p>Similar to &quot;struct&quot;, but instances of this type are immutable once constructed. The field accessor methods will not be marked with the &quot;:lvalue&quot; attribute.</p>
<p>Takes the same options as &quot;struct&quot;.</p> <h3>dumper_info</h3>
<pre>   my $info = Struct::Dumb::dumper_info( $struct );
</pre>
<p><i>Since version 0.15.</i></p>
<p>This function takes any instance of a Struct::Dumb-style struct and returns a hashref with the keys &quot;named&quot;, &quot;fields&quot;, and &quot;values&quot;. &quot;named&quot; is a boolean, which is true if the struct uses a named constructor. &quot;fields&quot; is an arrayref giving the names of the struct's fields. &quot;values&quot; is an arrayref giving the values for those fields in corresponding order.</p>
<p>This is just meant for tools like pretty printers to be able to inspect structures. We can't stop you from using it for nefarious purposes, but please don't.</p>
<p>If the given $struct is not an instance of a known class, an exception will be raised.</p>
<p>This function is not exported.</p> <h2>DATA::DUMP FILTER</h2>
<p><i>Since version 0.10.</i></p>
<p>If Data::Dump is loaded, an extra filter is applied so that struct instances are printed in a format matching that which would construct them.</p>

<pre>   struct Colour =&gt; [qw( red green blue )];
   use Data::Dump;
   my %hash = ( col =&gt; Colour( 0.8, 0.5, 0.2 ) );
   Data::Dump::dd \%hash;
   # prints {col =&gt; main::Colour(0.8, 0.5, 0.2)}
</pre> <h2>NOTES</h2> <h3>Allowing ARRAY dereference</h3>
<p>The way that forbidding access to instances as if they were ARRAY references is currently implemented uses an internal method on the generated structure class called &quot;_forbid_arrayification&quot;. If special circumstances require that this exception mechanism be bypassed, the method can be overloaded with an empty &quot;sub {}&quot; body, allowing the struct instances in that class to be accessed like normal ARRAY references. For good practice this should be limited by a &quot;local&quot; override.</p>
<p>For example, Devel::Cycle needs to access the instances as plain ARRAY references so it can walk the data structure looking for reference cycles.</p>

<pre>   use Devel::Cycle;
   {
      no warnings 'redefine';
      local *Point::_forbid_arrayification = sub {};
      memory_cycle_ok( $point );
   }
</pre> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>Consider adding an &quot;coerce_hash&quot; option, giving name of another function to convert structs to key/value pairs, or a HASH ref.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>

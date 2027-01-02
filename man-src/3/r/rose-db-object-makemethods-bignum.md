---
title: "Rose::DB::Object::MakeMethods::BigNum(3)"
name: "rose-db-object-makemethods-bignum"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-makemethods-bignum/"
description: "Rose::DB::Object::MakeMethods::BigNum – Create object methods for arbitrary-precision numeric attributes for Rose::DB::Object-derived objects."
---

<p>Rose::DB::Object::MakeMethods::BigNum – Create object methods for arbitrary-precision numeric attributes for Rose::DB::Object-derived objects.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyDBObject;
  our @ISA = qw(Rose::DB::Object);
  use Rose::DB::Object::MakeMethods::BigNum
  (
    bigint =&gt; 
    [
      count =&gt; 
      {
        with_init =&gt; 1,
        min       =&gt; 0,
      },
      # Important: specify very large integer values as strings
      tally =&gt; { default =&gt; '9223372036854775800' },
    ],
  );
  sub init_count { 12345 }
  ...
  $obj = MyDBObject-&gt;new(...);
  print $obj-&gt;count; # 12345
  print $obj-&gt;tally; # 9223372036854775800</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB::Object::MakeMethods::BigNum is a method maker that inherits from Rose::Object::MakeMethods. See the Rose::Object::MakeMethods documentation to learn about the interface. The method types provided by this module are described below.</p>
<p>All method types defined by this module are designed to work with objects that are subclasses of (or otherwise conform to the interface of) Rose::DB::Object. See the Rose::DB::Object documentation for more details.</p> <h2>METHODS TYPES</h2>
<dl> 
<dt><b>bigint</b></dt> 
<dd>Create get/set methods for big integer attributes. Values are stored internally and returned as Math::BigInt objects. When specifying very large integer values, use strings to be safe. (See an example in the synopsis above.)</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt><b>check_in ARRAYREF</b></dt> 
<dd>A reference to an array of valid values. When setting the attribute, if the new value is not equal to one of the valid values, a fatal error will occur.</dd> 
<dt><b>default VALUE</b></dt> 
<dd>Determines the default value of the attribute.</dd> 
<dt><b>hash_key NAME</b></dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt><b>init_method NAME</b></dt> 
<dd>The name of the method to call when initializing the value of an undefined attribute. Defaults to the method name with the prefix &quot;init_&quot; added. This option implies &quot;with_init&quot;.</dd> 
<dt><b>interface NAME</b></dt> 
<dd>Choose the interface. The default is &quot;get_set&quot;.</dd> 
<dt><b>max INT</b></dt> 
<dd>Get or set the maximum value this attribute is allowed to have.</dd> 
<dt><b>min INT</b></dt> 
<dd>Get or set the minimum value this attribute is allowed to have.</dd> 
<dt><b>with_init BOOL</b></dt> 
<dd>Modifies the behavior of the &quot;get_set&quot; and &quot;get&quot; interfaces. If the attribute is undefined, the method specified by the &quot;init_method&quot; option is called and the attribute is set to the return value of that method.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt><b>get_set</b></dt> 
<dd>Creates a get/set method for a big integer object attribute. When called with an argument, the value of the attribute is set. The current value of the attribute is returned.</dd> 
<dt><b>get</b></dt> 
<dd>Creates an accessor method for a big integer object attribute that returns the current value of the attribute.</dd> 
<dt><b>set</b></dt> 
<dd>Creates a mutator method for a big integer object attribute. When called with an argument, the value of the attribute is set. If called with no arguments, a fatal error will occur.</dd>
</dl>  <p>Example:</p>

<pre>    package MyDBObject;
    our @ISA = qw(Rose::DB::Object);
    use Rose::DB::Object::MakeMethods::BigNum
    (
      bigint =&gt; 
      [
        count =&gt; 
        {
          with_init =&gt; 1,
          min       =&gt; 0,
        },
        # Important: specify very large integer values as strings
        tally =&gt; { default =&gt; '9223372036854775800' },
      ],
    );
    sub init_count { 12345 }
    ...
    $obj = MyDBObject-&gt;new(...);
    print $obj-&gt;count; # 12345
    print $obj-&gt;tally; # 9223372036854775800
    $obj-&gt;count(-1); # Fatal error: minimum value is 0
</pre>  <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

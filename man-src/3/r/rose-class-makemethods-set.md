---
title: "Rose::Class::MakeMethods::Set(3)"
name: "rose-class-makemethods-set"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-class-makemethods-set/"
description: "Rose::Class::MakeMethods::Set – Create class methods to manage sets."
---

<p>Rose::Class::MakeMethods::Set – Create class methods to manage sets.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  use Rose::Class::MakeMethods::Set
  (
    inheritable_set =&gt;
    [
      required_name =&gt;
      {
        add_implies =&gt; 'add_valid_name',
        test_method =&gt; 'name_is_required', 
      },
    ],
    inherited_set =&gt;
    [
      valid_name =&gt;
      {
        test_method =&gt; 'name_is_valid', 
      },
    ],
  );
  ...
  package MySubClass;
  our @ISA = qw(MyClass);
  ...
  MyClass-&gt;add_valid_names('A', 'B', 'C');
  MyClass-&gt;add_required_name('D');
  $v1 = join(',', MyClass-&gt;valid_names);       # 'A,B,C,D';
  $r1 = join(',', MyClass-&gt;required_names);    # 'D'
  $v2 = join(',', MySubClass-&gt;valid_names);    # 'A,B,C,D';
  $r2 = join(',', MySubClass-&gt;required_names); # 'D'
  MySubClass-&gt;add_required_names('X', 'Y');
  $v2 = join(',', MySubClass-&gt;valid_names);    # 'A,B,C,D,X,Y';
  $r2 = join(',', MySubClass-&gt;required_names); # 'D,X,Y'
  MySubClass-&gt;delete_valid_names('B', 'X');
  $v1 = join(',', MyClass-&gt;valid_names);       # 'A,B,C,D';
  $r1 = join(',', MyClass-&gt;required_names);    # 'D'
  $v2 = join(',', MySubClass-&gt;valid_names);    # 'A,C,D,Y';
  $r2 = join(',', MySubClass-&gt;required_names); # 'D,X,Y'
  MySubClass-&gt;delete_required_name('D');
  $v1 = join(',', MyClass-&gt;valid_names);       # 'A,B,C,D';
  $r1 = join(',', MyClass-&gt;required_names);    # 'D'
  $v2 = join(',', MySubClass-&gt;valid_names);    # 'A,C,D,Y';
  $r2 = join(',', MySubClass-&gt;required_names); # 'X,Y'</code></pre><h2>DESCRIPTION</h2>
<p>Rose::Class::MakeMethods::Set is a method maker that inherits from Rose::Object::MakeMethods. See the Rose::Object::MakeMethods documentation to learn about the interface. The method types provided by this module are described below. All methods work only with classes, not objects.</p> <h2>METHODS TYPES</h2>
<dl> 
<dt><b>inheritable_set</b></dt> 
<dd>Create a family of class methods for managing an inheritable set of items, each with an optional associated value. Each item must be a string, or must stringify to a unique string value, since a hash is used internally to store the set. <p>The set is inherited by subclasses, but any subclass that accesses or manipulates the set in any way will immediately get its own private copy of the set <i>as it exists in the superclass at the time of the access or manipulation</i>. The superclass from which the set is copied is the closest (&quot;least super&quot;) class that has ever accessed or manipulated this set.</p> <p>These may sound like wacky rules, but it may help to know that this family of methods was created for use in the Rose::HTML::Objects family of modules to manage the set of required HTML attributes (and their optional default values) for various HTML tags.</p> </dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;add_implies&quot;</dt> 
<dd>A method name, or reference to a list of method names, to call when an item is added to the set. Each added attribute is passed as an argument to each method in the &quot;add_implies&quot; list.</dd> 
<dt>&quot;add_method&quot;</dt> 
<dd>The name of the class method used to add a single item to the set. Defaults to the method name with the prefix &quot;add_&quot; added.</dd> 
<dt>&quot;adds_method&quot;</dt> 
<dd>The name of the class method used to add one or more items to the set. Defaults to &quot;add_method&quot; with &quot;s&quot; added to the end.</dd> 
<dt>&quot;clear_method&quot;</dt> 
<dd>The name of the class method used to clear the contents of the set. Defaults to &quot;plural_name&quot; with a &quot;clear_&quot; prefix added.</dd> 
<dt>&quot;delete_implies&quot;</dt> 
<dd>A method name, or reference to a list of method names, to call when an item is removed from the set. Each deleted attribute is passed as an argument to each method in the &quot;delete_implies&quot; list.</dd> 
<dt>&quot;delete_method&quot;</dt> 
<dd>The name of the class method used to remove a single item from the set. Defaults to the method name with the prefix &quot;delete_&quot; added.</dd> 
<dt>&quot;deletes_method&quot;</dt> 
<dd>The name of the class method used to remove one or more items from the set. Defaults to &quot;plural_name&quot; with a &quot;delete_&quot; prefix added.</dd> 
<dt>&quot;hash_method&quot;</dt> 
<dd>The name of the class method that returns a reference to the actual hash that contains the set of items in scalar context, and a shallow copy of the hash in list context. Defaults to &quot;plural_name&quot; with &quot;_hash&quot; added to the end.</dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose the interface. This is kind of pointless since there is only one interface right now. Defaults to &quot;all&quot;, obviously.</dd> 
<dt>&quot;list_method&quot;</dt> 
<dd>The name of the class method that returns a reference to a sorted list of items in scalar context, or a sorted list in list context. If called with any arguments, the set is cleared with a call to &quot;clear_method&quot;, then the set is repopulated by passing all of the arguments to a call to &quot;adds_method&quot;. The method name defaults to &quot;plural_name&quot;.</dd> 
<dt>&quot;plural_name&quot;</dt> 
<dd>The plural name of the items, used to construct the default names for some other methods. Defaults to the method name with &quot;s&quot; added.</dd> 
<dt>&quot;test_method&quot;</dt> 
<dd>The name of the class method that tests for the existence of an item in the set. Defaults to the method name with the prefix &quot;is_&quot; added.</dd> 
<dt>&quot;value_method&quot;</dt> 
<dd>The name of the class method used to get and set the (optional) value associated with each item in the set. Defaults to the method name with &quot;_value&quot; added to the end.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;all&quot;</dt> 
<dd>Creates the entire family of methods described above. The example below illustrates their use.</dd>
</dl>  <p>Example:</p>

<pre>    package MyClass;
    use Rose::Class::MakeMethods::Set
    (
      inheritable_set =&gt;
      [
        valid_name =&gt;
        {
          test_method    =&gt; 'name_is_valid', 
          delete_implies =&gt; 'delete_required_name',
        },
        required_name =&gt;
        {
          add_implies =&gt; 'add_valid_name',
          test_method =&gt; 'name_is_required', 
        },
      ],
    );
    package MySubClass;
    our @ISA = qw(MyClass);
    ...
    MyClass-&gt;add_valid_names('A', 'B', 'C');
    MyClass-&gt;add_required_name('D');
    $v1 = join(',', MyClass-&gt;valid_names);       # 'A,B,C,D';
    $r1 = join(',', MyClass-&gt;required_names);    # 'D'
    $v2 = join(',', MySubClass-&gt;valid_names);    # 'A,B,C,D';
    $r2 = join(',', MySubClass-&gt;required_names); # 'D'
    MySubClass-&gt;add_required_names('X', 'Y');
    $v2 = join(',', MySubClass-&gt;valid_names);    # 'A,B,C,D,X,Y';
    $r2 = join(',', MySubClass-&gt;required_names); # 'D,X,Y'
    MySubClass-&gt;delete_valid_names('B', 'X');
    $v1 = join(',', MyClass-&gt;valid_names);       # 'A,B,C,D';
    $r1 = join(',', MyClass-&gt;required_names);    # 'D'
    $v2 = join(',', MySubClass-&gt;valid_names);    # 'A,C,D,Y';
    $r2 = join(',', MySubClass-&gt;required_names); # 'D,Y'
    MySubClass-&gt;delete_required_name('D');
    $v1 = join(',', MyClass-&gt;valid_names);       # 'A,B,C,D';
    $r1 = join(',', MyClass-&gt;required_names);    # 'D'
    $v2 = join(',', MySubClass-&gt;valid_names);    # 'A,C,D,Y';
    $r2 = join(',', MySubClass-&gt;required_names); # 'Y'
    MyClass-&gt;name_is_required('D');    # true
    MySubClass-&gt;name_is_required('D'); # false
    $h = MyClass-&gt;valid_names_hash;
    # Careful!  This is the actual hash used for set storage!
    # You should use delete_valid_name() instead!
    delete $h-&gt;{'C'}; 
    MySubClass-&gt;required_name_value(Y =&gt; 'xval');
    print MySubClass-&gt;required_name_value('Y'); # 'xval'
    %r = MySubClass-&gt;required_names_hash;
    print $r{'Y'}; # 'xval'
    # Okay: %r is a (shallow) copy, not the actual hash
    delete $r{'Y'};
</pre> <dl> 
<dt><b>inherited_set</b></dt> 
<dd>Create a family of class methods for managing an inherited set of items. Each item must be a string, or must stringify to a unique string value, since a hash is used internally to store the set. <p>An inherited set is made up of the union of the sets of all superclasses, minus any items that are explicitly deleted in the current class.</p> </dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;add_implies&quot;</dt> 
<dd>A method name, or reference to a list of method names, to call when an item is added to the set. Each added attribute is passed as an argument to each method in the &quot;add_implies&quot; list.</dd> 
<dt>&quot;add_method&quot;</dt> 
<dd>The name of the class method used to add a single item to the set. Defaults to the method name with the prefix &quot;add_&quot; added.</dd> 
<dt>&quot;adds_method&quot;</dt> 
<dd>The name of the class method used to add one or more items to the set. Defaults to &quot;add_method&quot; with &quot;s&quot; added to the end.</dd> 
<dt>&quot;cache_method&quot;</dt> 
<dd>The name of the class method used to retrieve (or generate, if it doesn't exist) the internal cache for the set. This should be considered a private method, but it is listed here because it does take up a spot in the method namespace. Defaults to &quot;plural_name&quot; with &quot;_cache&quot; added to the end.</dd> 
<dt>&quot;clear_method&quot;</dt> 
<dd>The name of the class method used to clear the contents of the set. Defaults to &quot;plural_name&quot; with a &quot;clear_&quot; prefix added.</dd> 
<dt>&quot;delete_implies&quot;</dt> 
<dd>A method name, or reference to a list of method names, to call when an item is removed from the set. Each deleted attribute is passed as an argument to each method in the &quot;delete_implies&quot; list.</dd> 
<dt>&quot;delete_method&quot;</dt> 
<dd>The name of the class method used to remove a single item from the set. Defaults to the method name with the prefix &quot;delete_&quot; added.</dd> 
<dt>&quot;deletes_method&quot;</dt> 
<dd>The name of the class method used to remove one or more items from the set. Defaults to &quot;plural_name&quot; with a &quot;delete_&quot; prefix added.</dd> 
<dt>&quot;hash_method&quot;</dt> 
<dd>The name of the class method that returns a hash (in list context) or a reference to a hash (in scalar context) that contains the set of items. The existence of a key in the hash indicates its existence in the set. Defaults to &quot;plural_name&quot; with &quot;_hash&quot; added to the end.</dd> 
<dt>&quot;inherit_method&quot;</dt> 
<dd>The name of the class method used to indicate that an inherited value that was previously deleted from the set should return to being inherited. Defaults to the method name with the prefix &quot;inherit_&quot; added.</dd> 
<dt>&quot;inherits_method&quot;</dt> 
<dd>The name of the class method used to indicate that one or more inherited values that were previously deleted from the set should return to being inherited. Defaults to the &quot;inherit_method&quot; name with &quot;s&quot; added to the end.</dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose the interface. This is kind of pointless since there is only one interface right now. Defaults to &quot;all&quot;, obviously.</dd> 
<dt>&quot;list_method&quot;</dt> 
<dd>The name of the class method that returns a reference to a sorted list of items in scalar context, or a sorted list in list context. If called with any arguments, the set is cleared with a call to &quot;clear_method&quot;, then the set is repopulated by passing all of the arguments to a call to &quot;adds_method&quot;. The method name defaults to &quot;plural_name&quot;.</dd> 
<dt>&quot;plural_name&quot;</dt> 
<dd>The plural name of the items, used to construct the default names for some other methods. Defaults to the method name with &quot;s&quot; added.</dd> 
<dt>&quot;test_method&quot;</dt> 
<dd>The name of the class method that tests for the existence of an item in the set. Defaults to the method name with the prefix &quot;is_&quot; added.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;all&quot;</dt> 
<dd>Creates the entire family of methods described above. The example below illustrates their use.</dd>
</dl>  <p>Example:</p>

<pre>    package MyClass;
    use Rose::Class::MakeMethods::Set
    (
      inherited_set =&gt;
      [
        valid_name =&gt;
        {
          test_method     =&gt; 'name_is_valid', 
          delete_implies  =&gt; 'delete_required_name',
          inherit_implies =&gt; 'inherit_required_name',
        },
        required_name =&gt;
        {
          add_implies =&gt; 'add_valid_name',
          test_method =&gt; 'name_is_required', 
        },
      ],
    );
    ...
    package MySubClass;
    our @ISA = qw(MyClass);
    ...
    MyClass-&gt;add_valid_names('A', 'B', 'C');
    MyClass-&gt;add_required_name('D');
    $v1 = join(',', MyClass-&gt;valid_names);       # 'A,B,C,D';
    $r1 = join(',', MyClass-&gt;required_names);    # 'D'
    $v2 = join(',', MySubClass-&gt;valid_names);    # 'A,B,C,D';
    $r2 = join(',', MySubClass-&gt;required_names); # 'D'
    MyClass-&gt;add_required_names('X', 'Y');
    $v2 = join(',', MySubClass-&gt;valid_names);    # 'A,B,C,D,X,Y';
    $r2 = join(',', MySubClass-&gt;required_names); # 'D,X,Y'
    MySubClass-&gt;delete_valid_names('B', 'X');
    $v1 = join(',', MyClass-&gt;valid_names);       # 'A,B,C,D,X,Y';
    $r1 = join(',', MyClass-&gt;required_names);    # 'D,X,Y'
    $v2 = join(',', MySubClass-&gt;valid_names);    # 'A,C,D,Y';
    $r2 = join(',', MySubClass-&gt;required_names); # 'D,Y'
    MySubClass-&gt;delete_required_name('D');
    $v1 = join(',', MyClass-&gt;valid_names);       # 'A,B,C,D,X,Y';
    $r1 = join(',', MyClass-&gt;required_names);    # 'D,X,Y'
    $v2 = join(',', MySubClass-&gt;valid_names);    # 'A,C,D,Y';
    $r2 = join(',', MySubClass-&gt;required_names); # 'Y'
    MySubClass-&gt;inherit_required_name('D');
    $v1 = join(',', MyClass-&gt;valid_names);       # 'A,B,C,D,X,Y';
    $r1 = join(',', MyClass-&gt;required_names);    # 'D,X,Y'
    $v2 = join(',', MySubClass-&gt;valid_names);    # 'A,C,D,Y';
    $r2 = join(',', MySubClass-&gt;required_names); # 'D,Y'
    MySubClass-&gt;delete_valid_name('D');
    $v1 = join(',', MyClass-&gt;valid_names);       # 'A,B,C,D,X,Y';
    $r1 = join(',', MyClass-&gt;required_names);    # 'D,X,Y'
    $v2 = join(',', MySubClass-&gt;valid_names);    # 'A,C,Y';
    $r2 = join(',', MySubClass-&gt;required_names); # 'Y'
    MySubClass-&gt;inherit_valid_name('D');
    $v1 = join(',', MyClass-&gt;valid_names);       # 'A,B,C,D,X,Y';
    $r1 = join(',', MyClass-&gt;required_names);    # 'D,X,Y'
    $v2 = join(',', MySubClass-&gt;valid_names);    # 'A,C,D,Y';
    $r2 = join(',', MySubClass-&gt;required_names); # 'D,Y'
    MyClass-&gt;delete_valid_name('D');
    $v1 = join(',', MyClass-&gt;valid_names);       # 'A,B,C,X,Y';
    $r1 = join(',', MyClass-&gt;required_names);    # 'X,Y'
    $v2 = join(',', MySubClass-&gt;valid_names);    # 'A,C,Y';
    $r2 = join(',', MySubClass-&gt;required_names); # 'Y'
    MySubClass-&gt;add_required_name('D');
    $v1 = join(',', MyClass-&gt;valid_names);       # 'A,B,C,X,Y';
    $r1 = join(',', MyClass-&gt;required_names);    # 'X,Y'
    $v2 = join(',', MySubClass-&gt;valid_names);    # 'A,C,D,Y';
    $r2 = join(',', MySubClass-&gt;required_names); # 'D,Y'
    $h = MyClass-&gt;valid_names_hash;
    # This has no affect on the set.  $h is not a reference to the 
    # actual hash used for set storage.
    delete $h-&gt;{'C'}; 
    $v1 = join(',', MyClass-&gt;valid_names);       # 'A,B,C,X,Y';
    $r1 = join(',', MyClass-&gt;required_names);    # 'X,Y'
</pre> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "Rose::Class::MakeMethods::Generic(3)"
name: "rose-class-makemethods-generic"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-class-makemethods-generic/"
description: "Rose::Class::MakeMethods::Generic – Create simple class methods."
---

<p>Rose::Class::MakeMethods::Generic – Create simple class methods.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  use Rose::Class::MakeMethods::Generic
  (
    scalar =&gt; 
    [
      'error',
      'type' =&gt; { interface =&gt; 'get_set_init' },
    ],
    inheritable_scalar =&gt; 'name',
  );
  sub init_type { 'special' }
  ...
  package MySubClass;
  our @ISA = qw(MyClass);
  ...
  MyClass-&gt;error(123);
  print MyClass-&gt;type; # 'special'
  MyClass-&gt;name('Fred');
  print MySubClass-&gt;name; # 'Fred'
  MyClass-&gt;name('Wilma');
  print MySubClass-&gt;name; # 'Wilma'
  MySubClass-&gt;name('Bam');
  print MyClass-&gt;name;    # 'Wilma'
  print MySubClass-&gt;name; # 'Bam'</code></pre><h2>DESCRIPTION</h2>
<p>Rose::Class::MakeMethods::Generic is a method maker that inherits from Rose::Object::MakeMethods. See the Rose::Object::MakeMethods documentation to learn about the interface. The method types provided by this module are described below. All methods work only with classes, not objects.</p> <h2>METHODS TYPES</h2>
<dl> 
<dt><b>scalar</b></dt> 
<dd>Create get/set methods for scalar class attributes.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;init_method&quot;</dt> 
<dd>The name of the class method to call when initializing the value of an undefined attribute. This option is only applicable when using the &quot;get_set_init&quot; interface. Defaults to the method name with the prefix &quot;init_&quot; added.</dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose one of the two possible interfaces. Defaults to &quot;get_set&quot;.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Creates a simple get/set accessor method for a class attribute. When called with an argument, the value of the attribute is set. The current value of the attribute is returned.</dd> 
<dt>&quot;get_set_init&quot;</dt> 
<dd>Behaves like the &quot;get_set&quot; interface unless the value of the attribute is undefined. In that case, the class method specified by the &quot;init_method&quot; option is called and the attribute is set to the return value of that method.</dd>
</dl>  <p>Example:</p>

<pre>    package MyClass;
    use Rose::Class::MakeMethods::Generic
    (
      scalar =&gt; 'power',
      'scalar --get_set_init' =&gt; 'name',
    );
    sub init_name { 'Fred' }
    ...
    MyClass-&gt;power(99);    # returns 99
    MyClass-&gt;name;         # returns &quot;Fred&quot;
    MyClass-&gt;name('Bill'); # returns &quot;Bill&quot;
</pre> <dl> 
<dt><b>inheritable_boolean</b></dt> 
<dd>Create get/set methods for boolean class attributes that are inherited by subclasses until/unless their values are changed.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose the interface. This is kind of pointless since there is only one interface right now. Defaults to &quot;get_set&quot;, obviously.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Creates a get/set accessor method for a class attribute. When called with an argument, the value of the attribute is set to 1 if that argument is true or 0 if it is false. The value of the attribute is then returned. <p>If called with no arguments, and if the attribute was never set for this class, then a left-most, breadth-first search of the parent classes is initiated. The value returned is taken from first parent class encountered that has ever had this attribute set.</p> </dd>
</dl>  <p>Example:</p>

<pre>    package MyClass;
    use Rose::Class::MakeMethods::Generic
    (
      inheritable_boolean =&gt; 'enabled',
    );
    ...
    package MySubClass;
    our @ISA = qw(MyClass);
    ...
    package MySubSubClass;
    our @ISA = qw(MySubClass);
    ...
    $x = MyClass-&gt;enabled;       # undef
    $y = MySubClass-&gt;enabled;    # undef
    $z = MySubSubClass-&gt;enabled; # undef
    MyClass-&gt;enabled(1);
    $x = MyClass-&gt;enabled;       # 1
    $y = MySubClass-&gt;enabled;    # 1
    $z = MySubSubClass-&gt;enabled; # 1
    MyClass-&gt;enabled(0);
    $x = MyClass-&gt;enabled;       # 0
    $y = MySubClass-&gt;enabled;    # 0
    $z = MySubSubClass-&gt;enabled; # 0
    MySubClass-&gt;enabled(1);
    $x = MyClass-&gt;enabled;       # 0
    $y = MySubClass-&gt;enabled;    # 1
    $z = MySubSubClass-&gt;enabled; # 1
    MyClass-&gt;enabled(1);
    MySubClass-&gt;enabled(undef);
    $x = MyClass-&gt;enabled;       # 1
    $y = MySubClass-&gt;enabled;    # 0
    $z = MySubSubClass-&gt;enabled; # 0
    MySubSubClass-&gt;enabled(1);
    $x = MyClass-&gt;enabled;       # 1
    $y = MySubClass-&gt;enabled;    # 0
    $z = MySubSubClass-&gt;enabled; # 0
</pre> <dl> 
<dt><b>inheritable_scalar</b></dt> 
<dd>Create get/set methods for scalar class attributes that are inherited by subclasses until/unless their values are changed.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose the interface. This is kind of pointless since there is only one interface right now. Defaults to &quot;get_set&quot;, obviously.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Creates a get/set accessor method for a class attribute. When called with an argument, the value of the attribute is set and then returned. <p>If called with no arguments, and if the attribute was never set for this class, then a left-most, breadth-first search of the parent classes is initiated. The value returned is taken from first parent class encountered that has ever had this attribute set.</p> </dd>
</dl>  <p>Example:</p>

<pre>    package MyClass;
    use Rose::Class::MakeMethods::Generic
    (
      inheritable_scalar =&gt; 'name',
    );
    ...
    package MySubClass;
    our @ISA = qw(MyClass);
    ...
    package MySubSubClass;
    our @ISA = qw(MySubClass);
    ...
    $x = MyClass-&gt;name;       # undef
    $y = MySubClass-&gt;name;    # undef
    $z = MySubSubClass-&gt;name; # undef
    MyClass-&gt;name('Fred');
    $x = MyClass-&gt;name;       # 'Fred'
    $y = MySubClass-&gt;name;    # 'Fred'
    $z = MySubSubClass-&gt;name; # 'Fred'
    MyClass-&gt;name('Wilma');
    $x = MyClass-&gt;name;       # 'Wilma'
    $y = MySubClass-&gt;name;    # 'Wilma'
    $z = MySubSubClass-&gt;name; # 'Wilma'
    MySubClass-&gt;name('Bam');
    $x = MyClass-&gt;name;       # 'Wilma'
    $y = MySubClass-&gt;name;    # 'Bam'
    $z = MySubSubClass-&gt;name; # 'Bam'
    MyClass-&gt;name('Koop');
    MySubClass-&gt;name(undef);
    $x = MyClass-&gt;name;       # 'Koop'
    $y = MySubClass-&gt;name;    # undef
    $z = MySubSubClass-&gt;name; # undef
    MySubSubClass-&gt;name('Sam');
    $x = MyClass-&gt;name;       # 'Koop'
    $y = MySubClass-&gt;name;    # undef
    $z = MySubSubClass-&gt;name; # 'Sam'
</pre> <dl> 
<dt><b>hash</b></dt> 
<dd>Create methods to manipulate a hash of class attributes.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;hash_key&quot;</dt> 
<dd>The key to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose which interface to use. Defaults to &quot;get_set&quot;.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>If called with no arguments, returns a list of key/value pairs in list context or a reference to the actual hash used to store values in scalar context. <p>If called with one argument, and that argument is a reference to a hash, that hash reference is used as the new value for the attribute. Returns a list of key/value pairs in list context or a reference to the actual hash used to store values in scalar context.</p> <p>If called with one argument, and that argument is a reference to an array, then a list of the hash values for each key in the array is returned.</p> <p>If called with one argument, and it is not a reference to a hash or an array, then the hash value for that key is returned.</p> <p>If called with an even number of arguments, they are taken as name/value pairs and are added to the hash. It then returns a list of key/value pairs in list context or a reference to the actual hash used to store values in scalar context.</p> <p>Passing an odd number of arguments greater than 1 causes a fatal error.</p> </dd> 
<dt>&quot;get_set_all&quot;</dt> 
<dd>If called with no arguments, returns a list of key/value pairs in list context or a reference to the actual hash used to store values in scalar context. <p>If called with one argument, and that argument is a reference to a hash, that hash reference is used as the new value for the attribute. Returns a list of key/value pairs in list context or a reference to the actual hash used to store values in scalar context.</p> <p>Otherwise, the hash is emptied and the arguments are taken as name/value pairs that are then added to the hash. It then returns a list of key/value pairs in list context or a reference to the actual hash used to store values in scalar context.</p> </dd> 
<dt>&quot;clear&quot;</dt> 
<dd>Sets the attribute to an empty hash.</dd> 
<dt>&quot;reset&quot;</dt> 
<dd>Sets the attribute to undef.</dd> 
<dt>&quot;delete&quot;</dt> 
<dd>Deletes the key(s) passed as arguments. Failure to pass any arguments causes a fatal error.</dd> 
<dt>&quot;exists&quot;</dt> 
<dd>Returns true of the argument exists in the hash, false otherwise. Failure to pass an argument or passing more than one argument causes a fatal error.</dd> 
<dt>&quot;keys&quot;</dt> 
<dd>Returns the keys of the hash in list context, or a reference to an array of the keys of the hash in scalar context. The keys are not sorted.</dd> 
<dt>&quot;names&quot;</dt> 
<dd>An alias for the &quot;keys&quot; interface.</dd> 
<dt>&quot;values&quot;</dt> 
<dd>Returns the values of the hash in list context, or a reference to an array of the values of the hash in scalar context. The values are not sorted.</dd>
</dl>  <p>Example:</p>

<pre>    package MyClass;
    use Rose::Class::MakeMethods::Generic
    (
      hash =&gt;
      [
        param        =&gt; { hash_key =&gt;'params' },
        params       =&gt; { interface=&gt;'get_set_all' },
        param_names  =&gt; { interface=&gt;'keys',   hash_key=&gt;'params' },
        param_values =&gt; { interface=&gt;'values', hash_key=&gt;'params' },
        param_exists =&gt; { interface=&gt;'exists', hash_key=&gt;'params' },
        delete_param =&gt; { interface=&gt;'delete', hash_key=&gt;'params' },
        clear_params =&gt; { interface=&gt;'clear', hash_key=&gt;'params' },
        reset_params =&gt; { interface=&gt;'reset', hash_key=&gt;'params' },
      ],
    );
    ...
    MyClass-&gt;params; # undef
    MyClass-&gt;params(a =&gt; 1, b =&gt; 2); # add pairs
    $val = MyClass-&gt;param('b'); # 2
    %params = MyClass-&gt;params; # copy hash keys and values
    $params = MyClass-&gt;params; # get hash ref
    MyClass-&gt;params({ c =&gt; 3, d =&gt; 4 }); # replace contents
    MyClass-&gt;param_exists('a'); # false
    $keys = join(',', sort MyClass-&gt;param_names);  # 'c,d'
    $vals = join(',', sort MyClass-&gt;param_values); # '3,4'
    MyClass-&gt;delete_param('c');
    MyClass-&gt;param(f =&gt; 7, g =&gt; 8);
    $vals = join(',', sort MyClass-&gt;param_values); # '4,7,8'
    MyClass-&gt;clear_params;
    $params = MyClass-&gt;params; # empty hash
    MyClass-&gt;reset_params;
    $params = MyClass-&gt;params; # undef
</pre> <dl> 
<dt><b>inheritable_hash</b></dt> 
<dd>Create methods to manipulate a hash of class attributes that can be inherited by subclasses. <p>The hash of attributes is inherited by subclasses using a one-time copy. Any subclass that accesses or manipulates the hash in any way will immediately get its own private copy of the hash <i>as it exists in the superclass at the time of the access or manipulation</i>.</p> <p>The superclass from which the hash is copied is the closest (&quot;least super&quot;) class that has ever accessed or manipulated this hash. The copy is a &quot;shallow&quot; copy, duplicating only the keys and values. Reference values are not recursively copied.</p> <p>Setting to hash to undef (using the 'reset' interface) will cause it to be re-copied from a superclass the next time it is accessed.</p> </dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;hash_key&quot;</dt> 
<dd>The key to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose which interface to use. Defaults to &quot;get_set&quot;.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>If called with no arguments, returns a list of key/value pairs in list context or a reference to the actual hash used to store values in scalar context. <p>If called with one argument, and that argument is a reference to a hash, that hash reference is used as the new value for the attribute. Returns a list of key/value pairs in list context or a reference to the actual hash used to store values in scalar context.</p> <p>If called with one argument, and that argument is a reference to an array, then a list of the hash values for each key in the array is returned.</p> <p>If called with one argument, and it is not a reference to a hash or an array, then the hash value for that key is returned.</p> <p>If called with an even number of arguments, they are taken as name/value pairs and are added to the hash. It then returns a list of key/value pairs in list context or a reference to the actual hash used to store values in scalar context.</p> <p>Passing an odd number of arguments greater than 1 causes a fatal error.</p> </dd> 
<dt>&quot;get_set_all&quot;</dt> 
<dd>If called with no arguments, returns a list of key/value pairs in list context or a reference to the actual hash used to store values in scalar context. <p>If called with one argument, and that argument is a reference to a hash, that hash reference is used as the new value for the attribute. Returns a list of key/value pairs in list context or a reference to the actual hash used to store values in scalar context.</p> <p>Otherwise, the hash is emptied and the arguments are taken as name/value pairs that are then added to the hash. It then returns a list of key/value pairs in list context or a reference to the actual hash used to store values in scalar context.</p> </dd> 
<dt>&quot;clear&quot;</dt> 
<dd>Sets the attribute to an empty hash.</dd> 
<dt>&quot;reset&quot;</dt> 
<dd>Sets the attribute to undef.</dd> 
<dt>&quot;delete&quot;</dt> 
<dd>Deletes the key(s) passed as arguments. Failure to pass any arguments causes a fatal error.</dd> 
<dt>&quot;exists&quot;</dt> 
<dd>Returns true of the argument exists in the hash, false otherwise. Failure to pass an argument or passing more than one argument causes a fatal error.</dd> 
<dt>&quot;keys&quot;</dt> 
<dd>Returns the keys of the hash in list context, or a reference to an array of the keys of the hash in scalar context. The keys are not sorted.</dd> 
<dt>&quot;names&quot;</dt> 
<dd>An alias for the &quot;keys&quot; interface.</dd> 
<dt>&quot;values&quot;</dt> 
<dd>Returns the values of the hash in list context, or a reference to an array of the values of the hash in scalar context. The values are not sorted.</dd>
</dl>  <p>Example:</p>

<pre>    package MyClass;
    use Rose::Class::MakeMethods::Generic
    (
      inheritable_hash =&gt;
      [
        param        =&gt; { hash_key =&gt;'params' },
        params       =&gt; { interface=&gt;'get_set_all' },
        param_names  =&gt; { interface=&gt;'keys',   hash_key=&gt;'params' },
        param_values =&gt; { interface=&gt;'values', hash_key=&gt;'params' },
        param_exists =&gt; { interface=&gt;'exists', hash_key=&gt;'params' },
        delete_param =&gt; { interface=&gt;'delete', hash_key=&gt;'params' },
        clear_params =&gt; { interface=&gt;'clear', hash_key=&gt;'params' },
        reset_params =&gt; { interface=&gt;'reset', hash_key=&gt;'params' },
      ],
    );
    ...
    package MySubClass;
    our @ISA = qw(MyClass);
    ...
    MyClass-&gt;params; # undef
    MyClass-&gt;params(a =&gt; 1, b =&gt; 2); # add pairs
    $val = MyClass-&gt;param('b'); # 2
    %params = MyClass-&gt;params; # copy hash keys and values
    $params = MyClass-&gt;params; # get hash ref
    # Inherit a copy of params from MyClass
    $params = MySubClass-&gt;params; # { a =&gt; 1, b =&gt; 2 }
    MyClass-&gt;params({ c =&gt; 3, d =&gt; 4 }); # replace contents
    # MySubClass params are still as the existed at the time
    # they were originally copied from MyClass
    $params = MySubClass-&gt;params; # { a =&gt; 1, b =&gt; 2 }
    # MySubClass can manipulate its own params as it wishes
    MySubClass-&gt;param(z =&gt; 9);
    $params = MySubClass-&gt;params; # { a =&gt; 1, b =&gt; 2, z =&gt; 9 }
    MyClass-&gt;param_exists('a'); # false
    $keys = join(',', sort MyClass-&gt;param_names);  # 'c,d'
    $vals = join(',', sort MyClass-&gt;param_values); # '3,4'
    # Reset params (set to undef) so that they will be re-copied
    # from MyClass the next time they're accessed
    MySubClass-&gt;reset_params;
    MyClass-&gt;delete_param('c');
    MyClass-&gt;param(f =&gt; 7, g =&gt; 8);
    $vals = join(',', sort MyClass-&gt;param_values); # '4,7,8'
    # Inherit a copy of params from MyClass
    $params = MySubClass-&gt;params; # { d =&gt; 4, f =&gt; 7, g =&gt; 8 }
</pre> <dl> 
<dt><b>inherited_hash</b></dt> 
<dd>Create a family of class methods for managing an inherited hash. <p>An inherited hash is made up of the union of the hashes of all superclasses, minus any keys that are explicitly deleted in the current class.</p> </dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;add_implies&quot;</dt> 
<dd>A method name, or reference to a list of method names, to call when a key is added to the hash. Each added name/value pair is passed to each method in the &quot;add_implies&quot; list, one pair at a time.</dd> 
<dt>&quot;add_method&quot;</dt> 
<dd>The name of the class method used to add a single name/value pair to the hash. Defaults to the method name with the prefix &quot;add_&quot; added.</dd> 
<dt>&quot;adds_method&quot;</dt> 
<dd>The name of the class method used to add one or more name/value pairs to the hash. Defaults to &quot;plural_name&quot; with the prefix &quot;add_&quot; added.</dd> 
<dt>&quot;cache_method&quot;</dt> 
<dd>The name of the class method used to retrieve (or generate, if it doesn't exist) the internal cache for the hash. This should be considered a private method, but it is listed here because it does take up a spot in the method namespace. Defaults to &quot;plural_name&quot; with &quot;_cache&quot; added to the end.</dd> 
<dt>&quot;clear_method&quot;</dt> 
<dd>The name of the class method used to clear the contents of the hash. Defaults to &quot;plural_name&quot; with a &quot;clear_&quot; prefix added.</dd> 
<dt>&quot;delete_implies&quot;</dt> 
<dd>A method name, or reference to a list of method names, to call when a key is removed from the hash. Each deleted key is passed as an argument to each method in the &quot;delete_implies&quot; list, one key per call.</dd> 
<dt>&quot;delete_method&quot;</dt> 
<dd>The name of the class method used to remove a single key from the hash. Defaults to the method name with the prefix &quot;delete_&quot; added.</dd> 
<dt>&quot;deletes_method&quot;</dt> 
<dd>The name of the class method used to remove one or more keys from the hash. Defaults to &quot;plural_name&quot; with a &quot;delete_&quot; prefix added.</dd> 
<dt>&quot;exists_method&quot;</dt> 
<dd>The name of the class method that tests for the existence of a key in the hash. Defaults to the method name with the suffix &quot;_exists&quot; added.</dd> 
<dt>&quot;get_set_all_method&quot;</dt> 
<dd>The name of the class method use to set or fetch the entire hash. The hash may be passed as a reference to a hash or as a list of name/value pairs. Returns the hash (in list context) or a reference to a hash (in scalar context). Defaults to &quot;plural_name&quot;.</dd> 
<dt>&quot;hash_method&quot;</dt> 
<dd>This is an alias for the &quot;get_set_all_method&quot; parameter.</dd> 
<dt>&quot;inherit_method&quot;</dt> 
<dd>The name of the class method used to indicate that an inherited key that was previously deleted from the hash should return to being inherited. Defaults to the method name with the prefix &quot;inherit_&quot; added.</dd> 
<dt>&quot;inherits_method&quot;</dt> 
<dd>The name of the class method used to indicate that one or more inherited keys that were previously deleted from the hash should return to being inherited. Defaults to the &quot;plural_name&quot; with the prefix &quot;inherit_&quot; added.</dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose the interface. This is kind of pointless since there is only one interface right now. Defaults to &quot;all&quot;, obviously.</dd> 
<dt>&quot;keys_method&quot;</dt> 
<dd>The name of the class method that returns a reference to a list of keys in scalar context, or a list of keys in list context. Defaults to &quot;plural_name&quot; with &quot;_keys&quot; added to the end.</dd> 
<dt>&quot;plural_name&quot;</dt> 
<dd>The plural version of the method name, used to construct the default names for some other methods. Defaults to the method name with &quot;s&quot; added.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;all&quot;</dt> 
<dd>Creates the entire family of methods described above. The example below illustrates their use.</dd>
</dl>  <p>Example:</p>

<pre>    package MyClass;
    use Rose::Class::MakeMethods::Generic
    (
      inherited_hash =&gt;
      [
        pet_color =&gt;
        {
          keys_method     =&gt; 'pets',
          delete_implies  =&gt; 'delete_special_pet_color',
          inherit_implies =&gt; 'inherit_special_pet_color',
        },
        special_pet_color =&gt;
        {
          keys_method     =&gt; 'special_pets',
          add_implies =&gt; 'add_pet_color',
        },
      ],
    );
    ...
    package MySubClass;
    our @ISA = qw(MyClass);
    ...
    MyClass-&gt;pet_colors(Fido =&gt; 'white',
                        Max  =&gt; 'black',
                        Spot =&gt; 'yellow');
    MyClass-&gt;special_pet_color(Toby =&gt; 'tan');
    MyClass-&gt;pets;              # Fido, Max, Spot, Toby
    MyClass-&gt;special_pets;      # Toby
    MySubClass-&gt;pets;           # Fido, Max, Spot, Toby
    MyClass-&gt;pet_color('Toby'); # tan
    MySubClass-&gt;special_pet_color(Toby =&gt; 'gold');
    MyClass-&gt;pet_color('Toby');         # tan
    MyClass-&gt;special_pet_color('Toby'); # tan
    MySubClass-&gt;pet_color('Toby');         # gold
    MySubClass-&gt;special_pet_color('Toby'); # gold
    MySubClass-&gt;inherit_pet_color('Toby');
    MySubClass-&gt;pet_color('Toby');         # tan
    MySubClass-&gt;special_pet_color('Toby'); # tan
    MyClass-&gt;delete_pet_color('Max');
    MyClass-&gt;pets;    # Fido, Spot, Toby
    MySubClass-&gt;pets; # Fido, Spot, Toby
    MyClass-&gt;special_pet_color(Max =&gt; 'mauve');
    MyClass-&gt;pets;    # Fido, Max, Spot, Toby
    MySubClass-&gt;pets; # Fido, Max, Spot, Toby
    MyClass-&gt;special_pets;    # Max, Toby
    MySubClass-&gt;special_pets; # Max, Toby
    MySubClass-&gt;delete_special_pet_color('Max');
    MyClass-&gt;pets;    # Fido, Max, Spot, Toby
    MySubClass-&gt;pets; # Fido, Max, Spot, Toby
    MyClass-&gt;special_pets;    # Max, Toby
    MySubClass-&gt;special_pets; # Toby
</pre> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

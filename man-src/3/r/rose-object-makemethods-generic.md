---
title: "Rose::Object::MakeMethods::Generic(3)"
name: "rose-object-makemethods-generic"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-object-makemethods-generic/"
description: "Rose::Object::MakeMethods::Generic – Create simple object methods."
---

<p>Rose::Object::MakeMethods::Generic – Create simple object methods.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Rose::Object::MakeMethods::Generic
  (
    scalar =&gt; 
    [
      'power',
      'error',
    ],
    'scalar --get_set_init' =&gt; 'name',
    'boolean --get_set_init' =&gt; 'is_tall',
    boolean =&gt; 
    [
      'is_red',
      'is_happy' =&gt; { default =&gt; 1 },
    ],
    array =&gt;
    [
      jobs       =&gt; {},
      job        =&gt; { interface =&gt; 'get_set_item', hash_key =&gt; 'jobs' },
      clear_jobs =&gt; { interface =&gt; 'clear', hash_key =&gt; 'jobs' },
      reset_jobs =&gt; { interface =&gt; 'reset', hash_key =&gt; 'jobs' },
    ],
    hash =&gt;
    [
      param        =&gt; { hash_key =&gt; 'params' },
      params       =&gt; { interface =&gt; 'get_set_all' },
      param_names  =&gt; { interface =&gt; 'keys', hash_key =&gt; 'params' },
      param_values =&gt; { interface =&gt; 'values', hash_key =&gt; 'params' },
      param_exists =&gt; { interface =&gt; 'exists', hash_key =&gt; 'params' },
      delete_param =&gt; { interface =&gt; 'delete', hash_key =&gt; 'params' },
      clear_params =&gt; { interface =&gt; 'clear', hash_key =&gt; 'params' },
      reset_params =&gt; { interface =&gt; 'reset', hash_key =&gt; 'params' },
    ],
  );
  sub init_name    { 'Fred' }
  sub init_is_tall { 1 }
  ...
  $obj = MyObject-&gt;new(power =&gt; 5);
  print $obj-&gt;name; # Fred
  $obj-&gt;do_something or die $obj-&gt;error;
  $obj-&gt;is_tall;        # true
  $obj-&gt;is_tall(undef); # false (but defined)
  $obj-&gt;is_tall;        # false (but defined)
  $obj-&gt;is_red;         # undef
  $obj-&gt;is_red(1234);   # true
  $obj-&gt;is_red('');     # false (but defined)
  $obj-&gt;is_red;         # false (but defined)
  $obj-&gt;is_happy;       # true
  $obj-&gt;params(a =&gt; 1, b =&gt; 2);   # add pairs
  $val = $obj-&gt;param('b');        # 2
  $obj-&gt;param_exists('x');        # false
  $obj-&gt;jobs('butcher', 'baker'); # add values
  $obj-&gt;job(0 =&gt; 'sailor');       # set value
  $job = $obj-&gt;job(0);            # 'sailor'</code></pre><h2>DESCRIPTION</h2>
<p>Rose::Object::MakeMethods::Generic is a method maker that inherits from Rose::Object::MakeMethods. See the Rose::Object::MakeMethods documentation to learn about the interface. The method types provided by this module are described below. All methods work only with hash-based objects.</p> <h2>METHODS TYPES</h2>
<dl> 
<dt><b>scalar</b></dt> 
<dd>Create get/set methods for scalar attributes.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;hash_key&quot;</dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt>&quot;init_method&quot;</dt> 
<dd>The name of the method to call when initializing the value of an undefined attribute. This option is only applicable when using the &quot;get_set_init&quot; interface. Defaults to the method name with the prefix &quot;init_&quot; added.</dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose one of the two possible interfaces. Defaults to &quot;get_set&quot;.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Creates a simple get/set accessor method for an object attribute. When called with an argument, the value of the attribute is set. The current value of the attribute is returned.</dd> 
<dt>&quot;get_set_init&quot;</dt> 
<dd>Behaves like the &quot;get_set&quot; interface unless the value of the attribute is undefined. In that case, the method specified by the &quot;init_method&quot; option is called and the attribute is set to the return value of that method.</dd>
</dl>  <p>Example:</p>

<pre>    package MyObject;
    use Rose::Object::MakeMethods::Generic
    (
      scalar =&gt; 'power',
      'scalar --get_set_init' =&gt; 'name',
    );
    sub init_name { 'Fred' }
    ...
    $obj-&gt;power(99);    # returns 99
    $obj-&gt;name;         # returns &quot;Fred&quot;
    $obj-&gt;name('Bill'); # returns &quot;Bill&quot;
</pre> <dl> 
<dt><b>boolean</b></dt> 
<dd>Create get/set methods for boolean attributes. For each argument to these methods, the only thing that matters is whether it evaluates to true or false. The return value is either, true, false (but defined), or undef if the value has never been set.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;default&quot;</dt> 
<dd>Determines the default value of the attribute. This option is only applicable when using the &quot;get_set&quot; interface.</dd> 
<dt>&quot;hash_key&quot;</dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt>&quot;init_method&quot;</dt> 
<dd>The name of the method to call when initializing the value of an undefined attribute. Again, the only thing that matters about the return value of this method is whether or not it is true or false. This option is only applicable when using the &quot;get_set_init&quot; interface. Defaults to the method name with the prefix &quot;init_&quot; added.</dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose one of the two possible interfaces. Defaults to &quot;get_set&quot;.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Creates a simple get/set accessor method for a boolean object attribute. When called with an argument, the value of the attribute is set to true if the argument evaluates to true, false (but defined) otherwise. The current value of the attribute is returned. <p>If Class::XSAccessor version 0.14 or later is installed and the &quot;ROSE_OBJECT_NO_CLASS_XSACCESOR&quot; environment variable is not set to a true value, then Class::XSAccessor will be used to generated the method.</p> </dd> 
<dt>&quot;get_set_init&quot;</dt> 
<dd>Behaves like the &quot;get_set&quot; interface unless the value of the attribute is undefined. In that case, the method specified by the &quot;init_method&quot; option is called and the attribute is set based on the boolean value of the return value of that method.</dd>
</dl>  <p>Example:</p>

<pre>    package MyObject;
    use Rose::Object::MakeMethods::Generic
    (
      'boolean --get_set_init' =&gt; 'is_tall',
      boolean =&gt; 
      [
        'is_red',
        'is_happy' =&gt; { default =&gt; 1 },
      ],
    );
    sub init_is_tall { 'blah' }
    ...
    $obj-&gt;is_tall;        # returns true
    $obj-&gt;is_tall(undef); # returns false (but defined)
    $obj-&gt;is_tall;        # returns false (but defined)
    $obj-&gt;is_red;         # returns undef
    $obj-&gt;is_red(1234);   # returns true
    $obj-&gt;is_red('');     # returns false (but defined)
    $obj-&gt;is_red;         # returns false (but defined)
    $obj-&gt;is_happy;       # returns true
</pre> <dl> 
<dt><b>hash</b></dt> 
<dd>Create methods to manipulate hash attributes.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;hash_key&quot;</dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt>&quot;init_method&quot;</dt> 
<dd>The name of the method to call when initializing the value of an undefined hash attribute. This method should return a reference to a hash, and is only applicable when using the &quot;get_set_init&quot; interface. Defaults to the method name with the prefix &quot;init_&quot; added.</dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose which interface to use. Defaults to &quot;get_set&quot;.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>If called with no arguments, returns a list of key/value pairs in list context or a reference to the actual hash stored by the object in scalar context. <p>If called with one argument, and that argument is a reference to a hash, that hash reference is used as the new value for the attribute. Returns a list of key/value pairs in list context or a reference to the actual hash stored by the object in scalar context.</p> <p>If called with one argument, and that argument is a reference to an array, then a list of the hash values for each key in the array is returned.</p> <p>If called with one argument, and it is not a reference to a hash or an array, then the hash value for that key is returned.</p> <p>If called with an even number of arguments, they are taken as name/value pairs and are added to the hash. It then returns a list of key/value pairs in list context or a reference to the actual hash stored by the object in scalar context.</p> <p>Passing an odd number of arguments greater than 1 causes a fatal error.</p> </dd> 
<dt>&quot;get_set_init&quot;</dt> 
<dd>Behaves like the &quot;get_set&quot; interface unless the attribute is undefined. In that case, the method specified by the &quot;init_method&quot; option is called and the attribute is set to the return value of that method, which should be a reference to a hash.</dd> 
<dt>&quot;get_set_inited&quot;</dt> 
<dd>Behaves like the &quot;get_set&quot; interface unless the attribute is undefined. In that case, it is initialized to an empty hash before proceeding as usual.</dd> 
<dt>&quot;get_set_all&quot;</dt> 
<dd>If called with no arguments, returns a list of key/value pairs in list context or a reference to the actual hash stored by the object in scalar context. <p>If called with one argument, and that argument is a reference to a hash, that hash reference is used as the new value for the attribute. Returns a list of key/value pairs in list context or a reference to the actual hash stored by the object in scalar context.</p> <p>Otherwise, the hash is emptied and the arguments are taken as name/value pairs that are then added to the hash. It then returns a list of key/value pairs in list context or a reference to the actual hash stored by the object in scalar context.</p> </dd> 
<dt>&quot;get_set_init_all&quot;</dt> 
<dd>Behaves like the &quot;get_set_all&quot; interface unless the attribute is undefined. In that case, the method specified by the &quot;init_method&quot; option is called and the attribute is set to the return value of that method, which should be a reference to a hash.</dd> 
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

<pre>    package MyObject;
    use Rose::Object::MakeMethods::Generic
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
    $obj = MyObject-&gt;new;
    $obj-&gt;params; # undef
    $obj-&gt;params(a =&gt; 1, b =&gt; 2); # add pairs
    $val = $obj-&gt;param('b'); # 2
    %params = $obj-&gt;params; # copy hash keys and values
    $params = $obj-&gt;params; # get hash ref
    $obj-&gt;params({ c =&gt; 3, d =&gt; 4 }); # replace contents
    $obj-&gt;param_exists('a'); # false
    $keys = join(',', sort $obj-&gt;param_names);  # 'c,d'
    $vals = join(',', sort $obj-&gt;param_values); # '3,4'
    $obj-&gt;delete_param('c');
    $obj-&gt;param(f =&gt; 7, g =&gt; 8);
    $vals = join(',', sort $obj-&gt;param_values); # '4,7,8'
    $obj-&gt;clear_params;
    $params = $obj-&gt;params; # empty hash
    $obj-&gt;reset_params;
    $params = $obj-&gt;params; # undef
</pre> <dl> 
<dt><b>array</b></dt> 
<dd>Create methods to manipulate array attributes.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;hash_key&quot;</dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt>&quot;init_method&quot;</dt> 
<dd>The name of the method to call when initializing the value of an undefined array attribute. This method should return a reference to an array. This option is only applicable when using the &quot;get_set_init&quot;, &quot;push&quot;, and &quot;add&quot; interfaces. When using the &quot;get_set_init&quot; interface, &quot;init_method&quot; defaults to the method name with the prefix &quot;init_&quot; added.</dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose which interface to use. Defaults to &quot;get_set&quot;.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>If called with no arguments, returns the array contents in list context or a reference to the actual array stored by the object in scalar context. <p>If called with one argument, and that argument is a reference to an array, that array reference is used as the new value for the attribute. Returns the array contents in list context or a reference to the actual array stored by the object in scalar context.</p> <p>If called with one argument, and that argument is not a reference to an array, or if called with more than one argument, then the array contents are replaced by the arguments. Returns the array contents in list context or a reference to the actual array stored by the object in scalar context.</p> </dd> 
<dt>&quot;get_set_init&quot;</dt> 
<dd>Behaves like the &quot;get_set&quot; interface unless the attribute is undefined. In that case, the method specified by the &quot;init_method&quot; option is called and the attribute is set to the return value of that method, which should be a reference to an array.</dd> 
<dt>&quot;get_set_inited&quot;</dt> 
<dd>Behaves like the &quot;get_set&quot; interface unless the attribute is undefined. In that case, it is initialized to an empty array before proceeding as usual.</dd> 
<dt>&quot;get_set_item&quot;</dt> 
<dd>If called with one argument, returns the item at that array index. <p>If called with two arguments, sets the item at the array index specified by the first argument to the value specified by the second argument.</p> <p>Failure to pass any arguments causes a fatal error.</p> </dd> 
<dt>&quot;exists&quot;</dt> 
<dd>Returns true of the argument exists in the hash, false otherwise. Failure to pass an argument or passing more than one argument causes a fatal error.</dd> 
<dt>&quot;add&quot;</dt> 
<dd>An alias for the &quot;push&quot; interface.</dd> 
<dt>&quot;push&quot;</dt> 
<dd>If called with a list or a reference to an array, the contents of the list or referenced array are added to the end of the array. If called with no arguments, a fatal error will occur.</dd> 
<dt>&quot;pop&quot;</dt> 
<dd>Remove an item from the end of the array and returns it. If an integer argument is passed, then that number of items is removed and returned. Otherwise, just one is removed and returned.</dd> 
<dt>&quot;shift&quot;</dt> 
<dd>Remove an item from the start of the array and returns it. If an integer argument is passed, then that number of items is removed and returned. Otherwise, just one is removed and returned.</dd> 
<dt>&quot;unshift&quot;</dt> 
<dd>If called with a list or a reference to an array, the contents of the list or referenced array are added to the start of the array. If called with no arguments, a fatal error will occur.</dd> 
<dt>&quot;clear&quot;</dt> 
<dd>Sets the attribute to an empty array.</dd> 
<dt>&quot;reset&quot;</dt> 
<dd>Sets the attribute to undef.</dd>
</dl>  <p>Example:</p>

<pre>    package MyObject;
    use Rose::Object::MakeMethods::Generic
    (
      array =&gt;
      [
        jobs       =&gt; {},
        job        =&gt; { interface =&gt; 'get_set_item', 
                        hash_key  =&gt; 'jobs' },
        clear_jobs =&gt; { interface =&gt; 'clear', hash_key =&gt; 'jobs' },
        reset_jobs =&gt; { interface =&gt; 'reset', hash_key =&gt; 'jobs' },
      ],
    );
    ...
    $obj = MyObject-&gt;new;
    $jobs = $obj-&gt;jobs; # undef
    $obj-&gt;clear_jobs();
    $jobs = $obj-&gt;jobs; # ref to empty array
    $obj-&gt;jobs('butcher', 'baker'); # add values
    $vals = join(',', $obj-&gt;jobs);  # 'butcher,baker'
    $obj-&gt;jobs([ 'candlestick', 'maker' ]); # replace values
    $vals = join(',', $obj-&gt;jobs); # 'candlestick,maker'
    $job = $obj-&gt;job(0);      # 'candlestick'
    $obj-&gt;job(0 =&gt; 'sailor'); # set value
    $job = $obj-&gt;job(0);      # 'sailor'
    $obj-&gt;reset_jobs;
    $jobs = $obj-&gt;jobs; # undef
</pre> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

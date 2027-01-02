---
title: "Rose::DB::Object::MakeMethods::Generic(3)"
name: "rose-db-object-makemethods-generic"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-makemethods-generic/"
description: "Rose::DB::Object::MakeMethods::Generic – Create generic object methods for Rose::DB::Object-derived objects."
---

<p>Rose::DB::Object::MakeMethods::Generic – Create generic object methods for Rose::DB::Object-derived objects.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyDBObject;
  our @ISA = qw(Rose::DB::Object);
  use Rose::DB::Object::MakeMethods::Generic
  (
    scalar =&gt; 
    [
      'type' =&gt; 
      {
        with_init =&gt; 1,
        check_in  =&gt; [ qw(AA AAA C D) ],
      },
      'set_type' =&gt; { hash_key =&gt; 'type' },
    ],
    character =&gt;
    [
      code =&gt; { length =&gt; 6 }
    ],
    varchar =&gt;
    [
      name =&gt; { length =&gt; 10 }
    ],
    boolean =&gt; 
    [
      'is_red',
      'is_happy' =&gt; { default =&gt; 1 },
    ],
  );
  sub init_type { 'C' }
  ...
  $obj = MyDBObject-&gt;new(...);
  print $obj-&gt;type; # C
  $obj-&gt;name('Bob');   # set
  $obj-&gt;set_type('C'); # set
  $obj-&gt;type('AA');    # set
  $obj-&gt;set_type; # Fatal error: no argument passed to "set" method
  $obj-&gt;name('C' x 40); # truncate on set
  print $obj-&gt;name;     # 'CCCCCCCCCC'
  $obj-&gt;code('ABC'); # pad on set
  print $obj-&gt;code;  # 'ABC   '
  eval { $obj-&gt;type('foo') }; # fatal error: invalid value
  print $obj-&gt;name, ' is ', $obj-&gt;type; # get
  $obj-&gt;is_red;         # returns undef
  $obj-&gt;is_red('true'); # returns 1 (assuming "true" a
                        # valid boolean literal according to
                        # $obj-&gt;db-&gt;parse_boolean('true'))
  $obj-&gt;is_red('');     # returns 0
  $obj-&gt;is_red;         # returns 0
  $obj-&gt;is_happy;       # returns 1
  ...
  package Person;
  our @ISA = qw(Rose::DB::Object);
  ...
  use Rose::DB::Object::MakeMethods::Generic
  (
    scalar =&gt; 'name',
    set =&gt; 
    [
      'nicknames',
      'parts' =&gt; { default =&gt; [ qw(arms legs) ] },
    ],
    # See the Rose::DB::Object::Metadata::Relationship::ManyToMany
    # documentation for a more complete example
    objects_by_map =&gt;
    [
      friends =&gt;
      {
        map_class    =&gt; 'FriendMap',
        manager_args =&gt; { sort_by =&gt; Friend-&gt;meta-&gt;table . '.name' },
      },
    ],
  );
  ...
  @parts = $person-&gt;parts; # ('arms', 'legs')
  $parts = $person-&gt;parts; # [ 'arms', 'legs' ]
  $person-&gt;nicknames('Jack', 'Gimpy');   # set with list
  $person-&gt;nicknames([ 'Slim', 'Gip' ]); # set with array ref
  print join(', ', map { $_-&gt;name } $person-&gt;friends);
  ...
  package Program;
  our @ISA = qw(Rose::DB::Object);
  ...
  use Rose::DB::Object::MakeMethods::Generic
  (
    objects_by_key =&gt;
    [
      bugs =&gt; 
      {
        class =&gt; 'Bug',
        key_columns =&gt;
        {
          # Map Program column names to Bug column names
          id      =&gt; 'program_id',
          version =&gt; 'version',
        },
        manager_args =&gt; 
        {
          sort_by =&gt; Bug-&gt;meta-&gt;table . '.date_submitted DESC',
        },
        query_args   =&gt; [ state =&gt; { ne =&gt; 'closed' } ],
      },
    ]
  );
  ...
  $prog = Program-&gt;new(id =&gt; 5, version =&gt; '3.0', ...);
  $bugs = $prog-&gt;bugs;
  # Calls (essentially):
  #
  # Rose::DB::Object::Manager-&gt;get_objects(
  #   db           =&gt; $prog-&gt;db, # share_db defaults to true
  #   object_class =&gt; 'Bug',
  #   query =&gt;
  #   {
  #     program_id =&gt; 5,     # value of $prog-&gt;id
  #     version    =&gt; '3.0', # value of $prog-&gt;version
  #     state      =&gt; { ne =&gt; 'closed' },
  #   },
  #   sort_by =&gt; 'date_submitted DESC');
  ...
  package Product;
  our @ISA = qw(Rose::DB::Object);
  ...
  use Rose::DB::Object::MakeMethods::Generic
  (
    object_by_key =&gt;
    [
      category =&gt; 
      {
        class =&gt; 'Category',
        key_columns =&gt;
        {
          # Map Product column names to Category column names
          category_id =&gt; 'id',
        },
      },
    ]
  );
  ...
  $product = Product-&gt;new(id =&gt; 5, category_id =&gt; 99);
  $category = $product-&gt;category;
  # $product-&gt;category call is roughly equivalent to:
  #
  # $cat = Category-&gt;new(id =&gt; $product-&gt;category_id,
  #                      db =&gt; $prog-&gt;db);
  #
  # $ret = $cat-&gt;load;
  # return $ret  unless($ret);
  # return $cat;</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB::Object::MakeMethods::Generic is a method maker that inherits from Rose::Object::MakeMethods. See the Rose::Object::MakeMethods documentation to learn about the interface. The method types provided by this module are described below.</p>
<p>All method types defined by this module are designed to work with objects that are subclasses of (or otherwise conform to the interface of) Rose::DB::Object. In particular, the object is expected to have a db method that returns a Rose::DB-derived object. See the Rose::DB::Object documentation for more details.</p> <h2>METHODS TYPES</h2>
<dl> 
<dt><b>array</b></dt> 
<dd>Create get/set methods for &quot;array&quot; attributes. A &quot;array&quot; column in a database table contains an ordered list of values. Not all databases support an &quot;array&quot; column type. Check the Rose::DB documentation for your database type.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt><b>default VALUE</b></dt> 
<dd>Determines the default value of the attribute. The value should be a reference to an array.</dd> 
<dt><b>hash_key NAME</b></dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt><b>interface NAME</b></dt> 
<dd>Choose the interface. The default is &quot;get_set&quot;.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt><b>get_set</b></dt> 
<dd>Creates a get/set method for a &quot;array&quot; object attribute. A &quot;array&quot; column in a database table contains an ordered list of values. <p>When setting the attribute, the value is passed through the parse_array method of the object's db attribute.</p> <p>When saving to the database, if the attribute value is defined, the method will pass the attribute value through the format_array method of the object's db attribute before returning it.</p> <p>When not saving to the database, the method returns the array as a list in list context, or as a reference to the array in scalar context.</p> </dd> 
<dt><b>get</b></dt> 
<dd>Creates an accessor method for a &quot;array&quot; object attribute. A &quot;array&quot; column in a database table contains an ordered list of values. <p>When saving to the database, if the attribute value is defined, the method will pass the attribute value through the format_array method of the object's db attribute before returning it.</p> <p>When not saving to the database, the method returns the array as a list in list context, or as a reference to the array in scalar context.</p> </dd> 
<dt><b>set</b></dt> 
<dd>Creates a mutator method for a &quot;array&quot; object attribute. A &quot;array&quot; column in a database table contains an ordered list of values. <p>When setting the attribute, the value is passed through the parse_array method of the object's db attribute.</p> <p>When saving to the database, if the attribute value is defined, the method will pass the attribute value through the format_array method of the object's db attribute before returning it.</p> <p>When not saving to the database, the method returns the array as a list in list context, or as a reference to the array in scalar context.</p> <p>If called with no arguments, a fatal error will occur.</p> </dd>
</dl>  <p>Example:</p>

<pre>    package Person;
    our @ISA = qw(Rose::DB::Object);
    ...
    use Rose::DB::Object::MakeMethods::Generic
    (
      array =&gt; 
      [
        'nicknames',
        set_nicks =&gt; { interface =&gt; 'set', hash_key =&gt; 'nicknames' },
        parts     =&gt; { default =&gt; [ qw(arms legs) ] },
      ],
    );
    ...
    @parts = $person-&gt;parts; # ('arms', 'legs')
    $parts = $person-&gt;parts; # [ 'arms', 'legs' ]
    $person-&gt;nicknames('Jack', 'Gimpy');   # set with list
    $person-&gt;nicknames([ 'Slim', 'Gip' ]); # set with array ref
    $person-&gt;set_nicks('Jack', 'Gimpy');   # set with list
    $person-&gt;set_nicks([ 'Slim', 'Gip' ]); # set with array ref
</pre> <dl> 
<dt><b>bitfield</b></dt> 
<dd>Create get/set methods for bitfield attributes.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt><b>default VALUE</b></dt> 
<dd>Determines the default value of the attribute.</dd> 
<dt><b>hash_key NAME</b></dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt><b>interface NAME</b></dt> 
<dd>Choose the interface. The default is &quot;get_set&quot;.</dd> 
<dt><b>intersects NAME</b></dt> 
<dd>Set the name of the &quot;intersects&quot; method. (See &quot;with_intersects&quot; below.) Defaults to the bitfield attribute method name with &quot;_intersects&quot; appended.</dd> 
<dt><b>bits INT</b></dt> 
<dd>The number of bits in the bitfield. Defaults to 32.</dd> 
<dt><b>with_intersects BOOL</b></dt> 
<dd>This option is only applicable with the &quot;get_set&quot; interface. <p>If true, create an &quot;intersects&quot; helper method in addition to the &quot;get_set&quot; method. The intersection method name will be the attribute method name with &quot;_intersects&quot; appended, or the value of the &quot;intersects&quot; option, if it is passed.</p> <p>The &quot;intersects&quot; method will return true if there is any intersection between its arguments and the value of the bitfield attribute (i.e., if Bit::Vector's Intersection method returns a value greater than zero), false (but defined) otherwise. Its argument is passed through the parse_bitfield method of the object's db attribute before being tested for intersection. Returns undef if the bitfield is not defined.</p> </dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt><b>get_set</b></dt> 
<dd>Creates a get/set method for a bitfield attribute. When setting the attribute, the value is passed through the parse_bitfield method of the object's db attribute before being assigned. <p>When saving to the database, the method will pass the attribute value through the format_bitfield method of the object's db attribute before returning it. Otherwise, the value is returned as-is.</p> </dd> 
<dt><b>get</b></dt> 
<dd>Creates an accessor method for a bitfield attribute. When saving to the database, the method will pass the attribute value through the format_bitfield method of the object's db attribute before returning it. Otherwise, the value is returned as-is.</dd> 
<dt><b>set</b></dt> 
<dd>Creates a mutator method for a bitfield attribute. When setting the attribute, the value is passed through the parse_bitfield method of the object's db attribute before being assigned. <p>When saving to the database, the method will pass the attribute value through the format_bitfield method of the object's db attribute before returning it. Otherwise, the value is returned as-is.</p> <p>If called with no arguments, a fatal error will occur.</p> </dd>
</dl>  <p>Example:</p>

<pre>    package MyDBObject;
    our @ISA = qw(Rose::DB::Object);
    use Rose::DB::Object::MakeMethods::Generic
    (
      bitfield =&gt; 
      [
        'flags' =&gt; { size =&gt; 32, default =&gt; 2 },
        'bits'  =&gt; { size =&gt; 16, with_intersects =&gt; 1 },
      ],
    );
    ...
    print $o-&gt;flags-&gt;to_Bin; # 00000000000000000000000000000010
    $o-&gt;bits('101');
    $o-&gt;bits_intersects('100'); # true
    $o-&gt;bits_intersects('010'); # false
</pre> <dl> 
<dt><b>boolean</b></dt> 
<dd>Create get/set methods for boolean attributes.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt><b>default VALUE</b></dt> 
<dd>Determines the default value of the attribute.</dd> 
<dt><b>hash_key NAME</b></dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt><b>interface NAME</b></dt> 
<dd>Choose the interface. The default is &quot;get_set&quot;.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt><b>get_set</b></dt> 
<dd>Creates a get/set method for a boolean attribute. When setting the attribute, if the value is &quot;true&quot; according to Perl's rules, it is compared to a list of &quot;common&quot; true and false values: 1, 0, 1.0 (with any number of zeros), 0.0 (with any number of zeros), t, true, f, false, yes, no. (All are case-insensitive.) If the value matches, then it is set to true (1) or false (0) accordingly. <p>If the value does not match any of those, then it is passed through the parse_boolean method of the object's db attribute. If parse_boolean returns true (1) or false (0), then the attribute is set accordingly. If parse_boolean returns undef, a fatal error will occur. If the value is &quot;false&quot; according to Perl's rules, the attribute is set to zero (0).</p> <p>When saving to the database, the method will pass the attribute value through the format_boolean method of the object's db attribute before returning it. Otherwise, the value is returned as-is.</p> </dd> 
<dt><b>get</b></dt> 
<dd>Creates an accessor method for a boolean attribute. When saving to the database, the method will pass the attribute value through the format_boolean method of the object's db attribute before returning it. Otherwise, the value is returned as-is.</dd> 
<dt><b>set</b></dt> 
<dd>Creates a mutator method for a boolean attribute. When setting the attribute, if the value is &quot;true&quot; according to Perl's rules, it is compared to a list of &quot;common&quot; true and false values: 1, 0, 1.0 (with any number of zeros), 0.0 (with any number of zeros), t, true, f, false, yes, no. (All are case-insensitive.) If the value matches, then it is set to true (1) or false (0) accordingly. <p>If the value does not match any of those, then it is passed through the parse_boolean method of the object's db attribute. If parse_boolean returns true (1) or false (0), then the attribute is set accordingly. If parse_boolean returns undef, a fatal error will occur. If the value is &quot;false&quot; according to Perl's rules, the attribute is set to zero (0).</p> <p>If called with no arguments, a fatal error will occur.</p> </dd>
</dl>  <p>Example:</p>

<pre>    package MyDBObject;
    our @ISA = qw(Rose::DB::Object);
    use Rose::DB::Object::MakeMethods::Generic
    (
      boolean =&gt; 
      [
        'is_red',
        'is_happy'  =&gt; { default =&gt; 1 },
        'set_happy' =&gt; { interface =&gt; 'set', hash_key =&gt; 'is_happy' },
      ],
    );
    $obj-&gt;is_red;         # returns undef
    $obj-&gt;is_red('true'); # returns 1 (assuming &quot;true&quot; a
                          # valid boolean literal according to
                          # $obj-&gt;db-&gt;parse_boolean('true'))
    $obj-&gt;is_red('');     # returns 0
    $obj-&gt;is_red;         # returns 0
    $obj-&gt;is_happy;       # returns 1
    $obj-&gt;set_happy(0);   # returns 0
    $obj-&gt;is_happy;       # returns 0
</pre> <dl> 
<dt><b>character</b></dt> 
<dd>Create get/set methods for fixed-length character string attributes.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt><b>check_in ARRAYREF</b></dt> 
<dd>A reference to an array of valid values. When setting the attribute, if the new value is not equal (string comparison) to one of the valid values, a fatal error will occur.</dd> 
<dt><b>default VALUE</b></dt> 
<dd>Determines the default value of the attribute.</dd> 
<dt><b>hash_key NAME</b></dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt><b>init_method NAME</b></dt> 
<dd>The name of the method to call when initializing the value of an undefined attribute. Defaults to the method name with the prefix &quot;init_&quot; added. This option implies &quot;with_init&quot;.</dd> 
<dt><b>interface NAME</b></dt> 
<dd>Choose the interface. The default is &quot;get_set&quot;.</dd> 
<dt><b>length INT</b></dt> 
<dd>The number of characters in the string. Any strings shorter than this will be padded with spaces to meet the length requirement. If length is omitted, the string will be left unmodified.</dd> 
<dt><b>overflow BEHAVIOR</b></dt> 
<dd>Determines the behavior when the value is greater than the number of characters specified by the &quot;length&quot; option. Valid values for BEHAVIOR are:</dd>
</dl> <dl> 
<dt><b>fatal</b></dt> 
<dd>Throw an exception.</dd> 
<dt><b>truncate</b></dt> 
<dd>Truncate the value to the correct length.</dd> 
<dt><b>warn</b></dt> 
<dd>Print a warning message.</dd>
</dl> 
<dl> 
<dt><b>with_init BOOL</b></dt> 
<dd>Modifies the behavior of the &quot;get_set&quot; and &quot;get&quot; interfaces. If the attribute is undefined, the method specified by the &quot;init_method&quot; option is called and the attribute is set to the return value of that method.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt><b>get_set</b></dt> 
<dd>Creates a get/set method for a fixed-length character string attribute. When setting, any strings longer than &quot;length&quot; will be truncated, and any strings shorter will be padded with spaces to meet the length requirement. If &quot;length&quot; is omitted, the string will be left unmodified.</dd> 
<dt><b>get</b></dt> 
<dd>Creates an accessor method for a fixed-length character string attribute.</dd> 
<dt><b>set</b></dt> 
<dd>Creates a mutator method for a fixed-length character string attribute. Any strings longer than &quot;length&quot; will be truncated, and any strings shorter will be padded with spaces to meet the length requirement. If &quot;length&quot; is omitted, the string will be left unmodified.</dd>
</dl>  <p>Example:</p>

<pre>    package MyDBObject;
    our @ISA = qw(Rose::DB::Object);
    use Rose::DB::Object::MakeMethods::Generic
    (
      character =&gt; 
      [
        'name' =&gt; { length =&gt; 3 },
      ],
    );
    ...
    $o-&gt;name('John'); # truncates on set
    print $o-&gt;name;   # 'Joh'
    $o-&gt;name('A'); # pads on set
    print $o-&gt;name;   # 'A  '
</pre> <dl> 
<dt><b>enum</b></dt> 
<dd>Create get/set methods for enum attributes.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt><b>default VALUE</b></dt> 
<dd>Determines the default value of the attribute.</dd> 
<dt><b>values ARRAYREF</b></dt> 
<dd>A reference to an array of the enum values. This attribute is required. When setting the attribute, if the new value is not equal (string comparison) to one of the enum values, a fatal error will occur.</dd> 
<dt><b>hash_key NAME</b></dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt><b>init_method NAME</b></dt> 
<dd>The name of the method to call when initializing the value of an undefined attribute. Defaults to the method name with the prefix &quot;init_&quot; added. This option implies &quot;with_init&quot;.</dd> 
<dt><b>interface NAME</b></dt> 
<dd>Choose the interface. The &quot;get_set&quot; interface is the default.</dd> 
<dt><b>with_init BOOL</b></dt> 
<dd>Modifies the behavior of the &quot;get_set&quot; and &quot;get&quot; interfaces. If the attribute is undefined, the method specified by the &quot;init_method&quot; option is called and the attribute is set to the return value of that method.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt><b>get_set</b></dt> 
<dd>Creates a get/set method for an enum attribute. When called with an argument, the value of the attribute is set. If the value is invalid, a fatal error will occur. The current value of the attribute is returned.</dd> 
<dt><b>get</b></dt> 
<dd>Creates an accessor method for an object attribute that returns the current value of the attribute.</dd> 
<dt><b>set</b></dt> 
<dd>Creates a mutator method for an object attribute. When called with an argument, the value of the attribute is set. If the value is invalid, a fatal error will occur. If called with no arguments, a fatal error will occur.</dd>
</dl>  <p>Example:</p>

<pre>    package MyDBObject;
    our @ISA = qw(Rose::DB::Object);
    use Rose::DB::Object::MakeMethods::Generic
    (
      enum =&gt; 
      [
        type  =&gt; { values =&gt; [ qw(main aux extra) ], default =&gt; 'aux' },
        stage =&gt; { values =&gt; [ qw(new std old) ], with_init =&gt; 1 },
      ],
    );
    sub init_stage { 'new' }
    ...
    $o = MyDBObject-&gt;new(...);
    print $o-&gt;type;   # aux
    print $o-&gt;stage;  # new
    $o-&gt;type('aux');  # set
    $o-&gt;stage('old'); # set
    eval { $o-&gt;type('foo') }; # fatal error: invalid value
    print $o-&gt;type, ' is at stage ', $o-&gt;stage; # get
</pre> <dl> 
<dt><b>integer</b></dt> 
<dd>Create get/set methods for integer attributes.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt><b>default VALUE</b></dt> 
<dd>Determines the default value of the attribute.</dd> 
<dt><b>hash_key NAME</b></dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt><b>init_method NAME</b></dt> 
<dd>The name of the method to call when initializing the value of an undefined attribute. Defaults to the method name with the prefix &quot;init_&quot; added. This option implies &quot;with_init&quot;.</dd> 
<dt><b>interface NAME</b></dt> 
<dd>Choose the interface. The &quot;get_set&quot; interface is the default.</dd> 
<dt><b>with_init BOOL</b></dt> 
<dd>Modifies the behavior of the &quot;get_set&quot; and &quot;get&quot; interfaces. If the attribute is undefined, the method specified by the &quot;init_method&quot; option is called and the attribute is set to the return value of that method.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt><b>get_set</b></dt> 
<dd>Creates a get/set method for an integer object attribute. When called with an argument, the value of the attribute is set. The current value of the attribute is returned.</dd> 
<dt><b>get</b></dt> 
<dd>Creates an accessor method for an integer object attribute that returns the current value of the attribute.</dd> 
<dt><b>set</b></dt> 
<dd>Creates a mutator method for an integer object attribute. When called with an argument, the value of the attribute is set. If called with no arguments, a fatal error will occur.</dd>
</dl>  <p>Example:</p>

<pre>    package MyDBObject;
    our @ISA = qw(Rose::DB::Object);
    use Rose::DB::Object::MakeMethods::Generic
    (
      integer =&gt; 
      [
        code =&gt; { default =&gt; 99  },
        type =&gt; { with_init =&gt; 1 }
      ],
    );
    sub init_type { 123 }
    ...
    $o = MyDBObject-&gt;new(...);
    print $o-&gt;code; # 99
    print $o-&gt;type; # 123
    $o-&gt;code(8675309); # set
    $o-&gt;type(42);      # set
</pre> <dl> 
<dt><b>objects_by_key</b></dt> 
<dd>Create get/set methods for an array of Rose::DB::Object-derived objects fetched based on a key formed from attributes of the current object.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt><b>class CLASS</b></dt> 
<dd>The name of the Rose::DB::Object-derived class of the objects to be fetched. This option is required.</dd> 
<dt><b>hash_key NAME</b></dt> 
<dd>The key inside the hash-based object to use for the storage of the fetched objects. Defaults to the name of the method.</dd> 
<dt><b>key_columns HASHREF</b></dt> 
<dd>A reference to a hash that maps column names in the current object to those in the objects to be fetched. This option is required.</dd> 
<dt><b>manager_args HASHREF</b></dt> 
<dd>A reference to a hash of arguments passed to the &quot;manager_class&quot; when fetching objects. If &quot;manager_class&quot; defaults to Rose::DB::Object::Manager, the following argument is added to the &quot;manager_args&quot; hash: &quot;object_class =&gt; CLASS&quot;, where CLASS is the value of the &quot;class&quot; option (see above). If &quot;manager_args&quot; includes a &quot;sort_by&quot; argument, be sure to prefix each column name with the appropriate table name. (See the synopsis for examples.)</dd> 
<dt><b>manager_class CLASS</b></dt> 
<dd>The name of the Rose::DB::Object::Manager-derived class used to fetch the objects. The &quot;manager_method&quot; class method is called on this class. Defaults to Rose::DB::Object::Manager.</dd> 
<dt><b>manager_method NAME</b></dt> 
<dd>The name of the class method to call on &quot;manager_class&quot; in order to fetch the objects. Defaults to &quot;get_objects&quot;.</dd> 
<dt><b>manager_count_method NAME</b></dt> 
<dd>The name of the class method to call on &quot;manager_class&quot; in order to count the objects. Defaults to &quot;get_objects_count&quot;.</dd> 
<dt><b>interface NAME</b></dt> 
<dd>Choose the interface. The &quot;get_set&quot; interface is the default.</dd> 
<dt><b>relationship OBJECT</b></dt> 
<dd>The Rose::DB::Object::Metadata::Relationship object that describes the &quot;key&quot; through which the &quot;objects_by_key&quot; are fetched. This is required when using the &quot;add_now&quot;, &quot;add_on_save&quot;, and &quot;get_set_on_save&quot; interfaces.</dd> 
<dt><b>share_db BOOL</b></dt> 
<dd>If true, the db attribute of the current object is shared with all of the objects fetched. Defaults to true.</dd> 
<dt><b>query_args ARRAYREF</b></dt> 
<dd>A reference to an array of arguments added to the value of the &quot;query&quot; parameter passed to the call to &quot;manager_class&quot;'s &quot;manager_method&quot; class method.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt><b>count</b></dt> 
<dd>Creates a method that will attempt to count Rose::DB::Object-derived objects based on a key formed from attributes of the current object, plus any additional parameters passed to the method call. Note that this method counts the objects <i>in the database at the time of the call</i>. This may be different than the number of objects attached to the current object or otherwise in memory. <p>Since the objects counted are partially determined by the arguments passed to the method, the count is not retained. It is simply returned. Each call counts the specified objects again, even if the arguments are the same as the previous call.</p> <p>If the first argument is a reference to a hash or array, it is converted to a reference to an array (if necessary) and taken as the value of the &quot;query&quot; parameter. All arguments are passed on to the &quot;manager_class&quot;'s &quot;manager_count_method&quot; method, augmented by the key formed from attributes of the current object. Query parameters are added to the existing contents of the &quot;query&quot; parameter. Other parameters replace existing parameters if the existing values are simple scalars, or augment existing parameters if the existing values are references to hashes or arrays.</p> <p>The count may fail for several reasons. The count will not even be attempted if any of the key attributes in the current object are undefined. Instead, undef (in scalar context) or an empty list (in list context) will be returned. If the call to &quot;manager_class&quot;'s &quot;manager_count_method&quot; method returns undef, the behavior is determined by the metadata object's error_mode. If the mode is &quot;return&quot;, that false value (in scalar context) or an empty list (in list context) is returned.</p> <p>If the count succeeds, the number is returned. (If the count finds zero objects, the count will be 0. This is still considered success.)</p> </dd> 
<dt><b>find</b></dt> 
<dd>Creates a method that will attempt to fetch Rose::DB::Object-derived objects based on a key formed from attributes of the current object, plus any additional parameters passed to the method call. Since the objects fetched are partially determined by the arguments passed to the method, the list of objects is not retained. It is simply returned. Each call fetches the requested objects again, even if the arguments are the same as the previous call. <p>If the first argument is a reference to a hash or array, it is converted to a reference to an array (if necessary) and taken as the value of the &quot;query&quot; parameter. All arguments are passed on to the &quot;manager_class&quot;'s &quot;manager_method&quot; method, augmented by the key formed from attributes of the current object. Query parameters are added to the existing contents of the &quot;query&quot; parameter. Other parameters replace existing parameters if the existing values are simple scalars, or augment existing parameters if the existing values are references to hashes or arrays.</p> <p>The fetch may fail for several reasons. The fetch will not even be attempted if any of the key attributes in the current object are undefined. Instead, undef (in scalar context) or an empty list (in list context) will be returned. If the call to &quot;manager_class&quot;'s &quot;manager_method&quot; method returns false, the behavior is determined by the metadata object's error_mode. If the mode is &quot;return&quot;, that false value (in scalar context) or an empty list (in list context) is returned.</p> <p>If the fetch succeeds, a list (in list context) or a reference to the array of objects (in scalar context) is returned. (If the fetch finds zero objects, the list or array reference will simply be empty. This is still considered success.)</p> </dd> 
<dt><b>iterator</b></dt> 
<dd>Behaves just like <b>find</b> but returns an iterator rather than an array or arrayref.</dd> 
<dt><b>get_set</b></dt> 
<dd>Creates a method that will attempt to fetch Rose::DB::Object-derived objects based on a key formed from attributes of the current object. <p>If passed a single argument of undef, the &quot;hash_key&quot; used to store the objects is set to undef. Otherwise, the argument(s) must be a list or reference to an array containing items in one or more of the following formats:</p> </dd>
</dl> <ul> <li>An object of type &quot;class&quot;.</li> <li>A reference to a hash containing method name/value pairs.</li> <li>A single scalar primary key value.</li>
</ul> <p>The latter two formats will be used to construct an object of type &quot;class&quot;. A single primary key value is only a valid argument format if the &quot;class&quot; in question has a single-column primary key. A hash reference argument must contain sufficient information for the object to be uniquely identified.</p>
<p>The list of object is assigned to &quot;hash_key&quot;. Note that these objects are <b>not</b> added to the database. Use the &quot;get_set_now&quot; or &quot;get_set_on_save&quot; interface to do that.</p>
<p>If called with no arguments and the hash key used to store the list of objects is defined, the list (in list context) or a reference to that array (in scalar context) of objects is returned. Otherwise, the objects are fetched.</p>
<p>The fetch may fail for several reasons. The fetch will not even be attempted if any of the key attributes in the current object are undefined. Instead, undef (in scalar context) or an empty list (in list context) will be returned. If the call to &quot;manager_class&quot;'s &quot;manager_method&quot; method returns false, the behavior is determined by the metadata object's error_mode. If the mode is &quot;return&quot;, that false value (in scalar context) or an empty list (in list context) is returned.</p>
<p>If the fetch succeeds, a list (in list context) or a reference to the array of objects (in scalar context) is returned. (If the fetch finds zero objects, the list or array reference will simply be empty. This is still considered success.)</p> <dl> 
<dt><b>get_set_now</b></dt> 
<dd>Creates a method that will attempt to fetch Rose::DB::Object-derived objects based on a key formed from attributes of the current object, and will also save the objects to the database when called with arguments. The objects do not have to already exist in the database; they will be inserted if needed. <p>If passed a single argument of undef, the list of objects is set to undef, causing it to be reloaded the next time the method is called with no arguments. (Pass a reference to an empty array to cause all of the existing objects to be deleted from the database.) Any pending &quot;set_on_save&quot; or &quot;add_on_save&quot; actions are discarded.</p> <p>Otherwise, the argument(s) must be a list or reference to an array containing items in one or more of the following formats:</p> </dd>
</dl> <ul> <li>An object of type &quot;class&quot;.</li> <li>A reference to a hash containing method name/value pairs.</li> <li>A single scalar primary key value.</li>
</ul> <p>The latter two formats will be used to construct an object of type &quot;class&quot;. A single primary key value is only a valid argument format if the &quot;class&quot; in question has a single-column primary key. A hash reference argument must contain sufficient information for the object to be uniquely identified.</p>
<p>The list of object is assigned to &quot;hash_key&quot;, the old objects are deleted from the database, and the new ones are added to the database. Any pending &quot;set_on_save&quot; or &quot;add_on_save&quot; actions are discarded.</p>
<p>When adding each object, if the object does not already exists in the database, it will be inserted. If the object was previously loaded from or saved to the database, it will be updated. Otherwise, it will be loaded.</p>
<p>The parent object must have been loaded or saved prior to setting the list of objects. If this method is called with arguments before the object has been loaded or saved, a fatal error will occur.</p>
<p>If called with no arguments and the hash key used to store the list of objects is defined, the list (in list context) or a reference to that array (in scalar context) of objects is returned. Otherwise, the objects are fetched.</p>
<p>The fetch may fail for several reasons. The fetch will not even be attempted if any of the key attributes in the current object are undefined. Instead, undef (in scalar context) or an empty list (in list context) will be returned. If the call to &quot;manager_class&quot;'s &quot;manager_method&quot; method returns false, the behavior is determined by the metadata object's error_mode. If the mode is &quot;return&quot;, that false value (in scalar context) or an empty list (in list context) is returned.</p>
<p>If the fetch succeeds, a list (in list context) or a reference to the array of objects (in scalar context) is returned. (If the fetch finds zero objects, the list or array reference will simply be empty. This is still considered success.)</p> <dl> 
<dt><b>get_set_on_save</b></dt> 
<dd>Creates a method that will attempt to fetch Rose::DB::Object-derived objects based on a key formed from attributes of the current object, and will also save the objects to the database when the &quot;parent&quot; object is saved. The objects do not have to already exist in the database; they will be inserted if needed. <p>If passed a single argument of undef, the list of objects is set to undef, causing it to be reloaded the next time the method is called with no arguments. (Pass a reference to an empty array to cause all of the existing objects to be deleted from the database when the parent is saved.)</p> <p>Otherwise, the argument(s) must be a list or reference to an array containing items in one or more of the following formats:</p> </dd>
</dl> <ul> <li>An object of type &quot;class&quot;.</li> <li>A reference to a hash containing method name/value pairs.</li> <li>A single scalar primary key value.</li>
</ul> <p>The latter two formats will be used to construct an object of type &quot;class&quot;. A single primary key value is only a valid argument format if the &quot;class&quot; in question has a single-column primary key. A hash reference argument must contain sufficient information for the object to be uniquely identified.</p>
<p>The list of object is assigned to &quot;hash_key&quot;. The old objects are scheduled to be deleted from the database and the new ones are scheduled to be added to the database when the parent is saved. Any pending &quot;set_on_save&quot; or &quot;add_on_save&quot; actions are discarded.</p>
<p>When adding each object when the parent is saved, if the object does not already exists in the database, it will be inserted. If the object was previously loaded from or saved to the database, it will be updated. Otherwise, it will be loaded.</p>
<p>If called with no arguments and the hash key used to store the list of objects is defined, the list (in list context) or a reference to that array (in scalar context) of objects is returned. Otherwise, the objects are fetched.</p>
<p>The fetch may fail for several reasons. The fetch will not even be attempted if any of the key attributes in the current object are undefined. Instead, undef (in scalar context) or an empty list (in list context) will be returned. If the call to &quot;manager_class&quot;'s &quot;manager_method&quot; method returns false, the behavior is determined by the metadata object's error_mode. If the mode is &quot;return&quot;, that false value (in scalar context) or an empty list (in list context) is returned.</p>
<p>If the fetch succeeds, a list (in list context) or a reference to the array of objects (in scalar context) is returned. (If the fetch finds zero objects, the list or array reference will simply be empty. This is still considered success.)</p> <dl> 
<dt><b>add_now</b></dt> 
<dd>Creates a method that will add to a list of Rose::DB::Object-derived objects that are related to the current object by a key formed from attributes of the current object. The objects do not have to already exist in the database; they will be inserted if needed. <p>This method returns the list of objects added when called in list context, and the number of objects added when called in scalar context. If one or more objects could not be added, undef (in scalar context) or an empty list (in list context) is returned and the parent object's error attribute is set.</p> <p>If passed an empty list, the method does nothing and the parent object's error attribute is set.</p> <p>If passed any arguments, the parent object must have been loaded or saved prior to adding to the list of objects. If this method is called with a non-empty list as an argument before the parent object has been loaded or saved, a fatal error will occur.</p> <p>The argument(s) must be a list or reference to an array containing items in one or more of the following formats:</p> </dd>
</dl> <ul> <li>An object of type &quot;class&quot;.</li> <li>A reference to a hash containing method name/value pairs.</li> <li>A single scalar primary key value.</li>
</ul> <p>The latter two formats will be used to construct an object of type &quot;class&quot;. A single primary key value is only a valid argument format if the &quot;class&quot; in question has a single-column primary key. A hash reference argument must contain sufficient information for the object to be uniquely identified.</p>
<p>These objects are linked to the parent object (by setting the appropriate key attributes) and then added to the database.</p>
<p>When adding each object, if the object does not already exists in the database, it will be inserted. If the object was previously loaded from or saved to the database, it will be updated. Otherwise, it will be loaded.</p>
<p>The parent object's list of related objects is then set to undef, causing the related objects to be reloaded from the database the next time they're needed.</p> <dl> 
<dt><b>add_on_save</b></dt> 
<dd>Creates a method that will add to a list of Rose::DB::Object-derived objects that are related to the current object by a key formed from attributes of the current object. The objects will be added to the database when the parent object is saved. The objects do not have to already exist in the database; they will be inserted if needed. <p>This method returns the list of objects to be added when called in list context, and the number of items to be added when called in scalar context.</p> <p>If passed an empty list, the method does nothing and the parent object's error attribute is set.</p> <p>Otherwise, the argument(s) must be a list or reference to an array containing items in one or more of the following formats:</p> </dd>
</dl> <ul> <li>An object of type &quot;class&quot;.</li> <li>A reference to a hash containing method name/value pairs.</li> <li>A single scalar primary key value.</li>
</ul> <p>The latter two formats will be used to construct an object of type &quot;class&quot;. A single primary key value is only a valid argument format if the &quot;class&quot; in question has a single-column primary key. A hash reference argument must contain sufficient information for the object to be uniquely identified.</p>
<p>These objects are linked to the parent object (by setting the appropriate key attributes, whether or not they're defined in the parent object) and are scheduled to be added to the database when the parent object is saved. They are also added to the parent object's current list of related objects, if the list is defined at the time of the call.</p>
<p>When adding each object when the parent is saved, if the object does not already exists in the database, it will be inserted. If the object was previously loaded from or saved to the database, it will be updated. Otherwise, it will be loaded.</p>  <p>Example setup:</p>

<pre>    # CLASS     DB TABLE
    # -------   --------
    # Program   programs
    # Bug       bugs
    package Program;
    our @ISA = qw(Rose::DB::Object);
    ...
    # You will almost never call the method-maker directly
    # like this.  See the Rose::DB::Object::Metadata docs
    # for examples of more common usage.
    use Rose::DB::Object::MakeMethods::Generic
    (
      objects_by_key =&gt;
      [
        find_bugs =&gt; 
        {
          interface =&gt; 'find',
          class     =&gt; 'Bug',
          key_columns =&gt;
          {
            # Map Program column names to Bug column names
            id      =&gt; 'program_id',
            version =&gt; 'version',
          },
          manager_args =&gt; { sort_by =&gt; 'date_submitted DESC' },
        },
        bugs =&gt; 
        {
          interface =&gt; '...', # get_set, get_set_now, get_set_on_save
          class     =&gt; 'Bug',
          key_columns =&gt;
          {
            # Map Program column names to Bug column names
            id      =&gt; 'program_id',
            version =&gt; 'version',
          },
          manager_args =&gt; { sort_by =&gt; 'date_submitted DESC' },
          query_args   =&gt; { state =&gt; { ne =&gt; 'closed' } },
        },
        add_bugs =&gt; 
        {
          interface =&gt; '...', # add_now or add_on_save
          class     =&gt; 'Bug',
          key_columns =&gt;
          {
            # Map Program column names to Bug column names
            id      =&gt; 'program_id',
            version =&gt; 'version',
          },
          manager_args =&gt; { sort_by =&gt; 'date_submitted DESC' },
          query_args   =&gt; { state =&gt; { ne =&gt; 'closed' } },
        },
      ]
    );
    ...
</pre>
<p>Example - find interface:</p>

<pre>    # Read from the programs table
    $prog = Program-&gt;new(id =&gt; 5)-&gt;load;
    # Read from the bugs table
    $bugs = $prog-&gt;find_bugs;
    # Calls (essentially):
    #
    # Rose::DB::Object::Manager-&gt;get_objects(
    #   db           =&gt; $prog-&gt;db, # share_db defaults to true
    #   object_class =&gt; 'Bug',
    #   query =&gt;
    #   [
    #     program_id =&gt; 5,     # value of $prog-&gt;id
    #     version    =&gt; '3.0', # value of $prog-&gt;version
    #   ],
    #   sort_by =&gt; 'date_submitted DESC');
    # Augment query
    $bugs = $prog-&gt;find_bugs({ state =&gt; 'open' });
    # Calls (essentially):
    #
    # Rose::DB::Object::Manager-&gt;get_objects(
    #   db           =&gt; $prog-&gt;db, # share_db defaults to true
    #   object_class =&gt; 'Bug',
    #   query =&gt;
    #   [
    #     program_id =&gt; 5,     # value of $prog-&gt;id
    #     version    =&gt; '3.0', # value of $prog-&gt;version
    #     state      =&gt; 'open',
    #   ],
    #   sort_by =&gt; 'date_submitted DESC');
    ...
    # Augment query and replace sort_by value
    $bugs = $prog-&gt;find_bugs(query   =&gt; [ state =&gt; 'defunct' ], 
                             sort_by =&gt; 'name');
    # Calls (essentially):
    #
    # Rose::DB::Object::Manager-&gt;get_objects(
    #   db           =&gt; $prog-&gt;db, # share_db defaults to true
    #   object_class =&gt; 'Bug',
    #   query =&gt;
    #   [
    #     program_id =&gt; 5,     # value of $prog-&gt;id
    #     version    =&gt; '3.0', # value of $prog-&gt;version
    #     state      =&gt; 'defunct',
    #   ],
    #   sort_by =&gt; 'name');
    ...
</pre>
<p>Example - get_set interface:</p>

<pre>    # Read from the programs table
    $prog = Program-&gt;new(id =&gt; 5)-&gt;load;
    # Read from the bugs table
    $bugs = $prog-&gt;bugs;
    # Calls (essentially):
    #
    # Rose::DB::Object::Manager-&gt;get_objects(
    #   db           =&gt; $prog-&gt;db, # share_db defaults to true
    #   object_class =&gt; 'Bug',
    #   query =&gt;
    #   [
    #     program_id =&gt; 5,     # value of $prog-&gt;id
    #     version    =&gt; '3.0', # value of $prog-&gt;version
    #     state      =&gt; { ne =&gt; 'closed' },
    #   ],
    #   sort_by =&gt; 'date_submitted DESC');
    ...
    $prog-&gt;version($new_version); # Does not hit the db
    $prog-&gt;bugs(@new_bugs);       # Does not hit the db
    # @new_bugs can contain any mix of these types:
    #
    # @new_bugs =
    # (
    #   123,                 # primary key value
    #   { id =&gt; 456 },       # method name/value pairs
    #   Bug-&gt;new(id =&gt; 789), # object
    # );
    # Write to the programs table only.  The bugs table is not
    # updated. See the get_set_now and get_set_on_save method
    # types for ways to write to the bugs table.
    $prog-&gt;save;
</pre>
<p>Example - get_set_now interface:</p>

<pre>    # Read from the programs table
    $prog = Program-&gt;new(id =&gt; 5)-&gt;load;
    # Read from the bugs table
    $bugs = $prog-&gt;bugs;
    $prog-&gt;name($new_name); # Does not hit the db
    # Writes to the bugs table, deleting existing bugs and
    # replacing them with @new_bugs (which must be an array
    # of Bug objects, either existing or new)
    $prog-&gt;bugs(@new_bugs); 
    # @new_bugs can contain any mix of these types:
    #
    # @new_bugs =
    # (
    #   123,                 # primary key value
    #   { id =&gt; 456 },       # method name/value pairs
    #   Bug-&gt;new(id =&gt; 789), # object
    # );
    # Write to the programs table
    $prog-&gt;save;
</pre>
<p>Example - get_set_on_save interface:</p>

<pre>    # Read from the programs table
    $prog = Program-&gt;new(id =&gt; 5)-&gt;load;
    # Read from the bugs table
    $bugs = $prog-&gt;bugs;
    $prog-&gt;name($new_name); # Does not hit the db
    $prog-&gt;bugs(@new_bugs); # Does not hit the db
    # @new_bugs can contain any mix of these types:
    #
    # @new_bugs =
    # (
    #   123,                 # primary key value
    #   { id =&gt; 456 },       # method name/value pairs
    #   Bug-&gt;new(id =&gt; 789), # object
    # );
    # Write to the programs table and the bugs table, deleting any
    # existing bugs and replacing them with @new_bugs (which must be
    # an array of Bug objects, either existing or new)
    $prog-&gt;save;
</pre>
<p>Example - add_now interface:</p>

<pre>    # Read from the programs table
    $prog = Program-&gt;new(id =&gt; 5)-&gt;load;
    # Read from the bugs table
    $bugs = $prog-&gt;bugs;
    $prog-&gt;name($new_name); # Does not hit the db
    # Writes to the bugs table, adding @new_bugs to the current
    # list of bugs for this program
    $prog-&gt;add_bugs(@new_bugs);
    # @new_bugs can contain any mix of these types:
    #
    # @new_bugs =
    # (
    #   123,                 # primary key value
    #   { id =&gt; 456 },       # method name/value pairs
    #   Bug-&gt;new(id =&gt; 789), # object
    # );
    # Read from the bugs table, getting the full list of bugs, 
    # including the ones that were added above.
    $bugs = $prog-&gt;bugs;
    # Write to the programs table only
    $prog-&gt;save;
</pre>
<p>Example - add_on_save interface:</p>

<pre>    # Read from the programs table
    $prog = Program-&gt;new(id =&gt; 5)-&gt;load;
    # Read from the bugs table
    $bugs = $prog-&gt;bugs;
    $prog-&gt;name($new_name);      # Does not hit the db
    $prog-&gt;add_bugs(@new_bugs);  # Does not hit the db
    $prog-&gt;add_bugs(@more_bugs); # Does not hit the db
    # @new_bugs and @more_bugs can contain any mix of these types:
    #
    # @new_bugs =
    # (
    #   123,                 # primary key value
    #   { id =&gt; 456 },       # method name/value pairs
    #   Bug-&gt;new(id =&gt; 789), # object
    # );
    # Write to the programs table and the bugs table, adding
    # @new_bugs to the current list of bugs for this program
    $prog-&gt;save;
</pre> <dl> 
<dt><b>objects_by_map</b></dt> 
<dd>Create methods that fetch Rose::DB::Object-derived objects via an intermediate Rose::DB::Object-derived class that maps between two other Rose::DB::Object-derived classes. See the Rose::DB::Object::Metadata::Relationship::ManyToMany documentation for a more complete example of this type of method in action.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt><b>hash_key NAME</b></dt> 
<dd>The key inside the hash-based object to use for the storage of the fetched objects. Defaults to the name of the method.</dd> 
<dt><b>interface NAME</b></dt> 
<dd>Choose the interface. The &quot;get_set&quot; interface is the default.</dd> 
<dt><b>manager_args HASHREF</b></dt> 
<dd>A reference to a hash of arguments passed to the &quot;manager_class&quot; when fetching objects. If &quot;manager_args&quot; includes a &quot;sort_by&quot; argument, be sure to prefix each column name with the appropriate table name. (See the synopsis for examples.)</dd> 
<dt><b>manager_class CLASS</b></dt> 
<dd>The name of the Rose::DB::Object::Manager-derived class that the &quot;map_class&quot; will use to fetch records. Defaults to Rose::DB::Object::Manager.</dd> 
<dt><b>manager_method NAME</b></dt> 
<dd>The name of the class method to call on &quot;manager_class&quot; in order to fetch the objects. Defaults to &quot;get_objects&quot;.</dd> 
<dt><b>manager_count_method NAME</b></dt> 
<dd>The name of the class method to call on &quot;manager_class&quot; in order to count the objects. Defaults to &quot;get_objects_count&quot;.</dd> 
<dt><b>map_class CLASS</b></dt> 
<dd>The name of the Rose::DB::Object-derived class that maps between the other two Rose::DB::Object-derived classes. This class must have a foreign key and/or &quot;many to one&quot; relationship for each of the two tables that it maps between.</dd> 
<dt><b>map_from NAME</b></dt> 
<dd>The name of the &quot;many to one&quot; relationship or foreign key in &quot;map_class&quot; that points to the object of the class that this relationship exists in. Setting this value is only necessary if the &quot;map_class&quot; has more than one foreign key or &quot;many to one&quot; relationship that points to one of the classes that it maps between.</dd> 
<dt><b>map_to NAME</b></dt> 
<dd>The name of the &quot;many to one&quot; relationship or foreign key in &quot;map_class&quot; that points to the &quot;foreign&quot; object to be fetched. Setting this value is only necessary if the &quot;map_class&quot; has more than one foreign key or &quot;many to one&quot; relationship that points to one of the classes that it maps between.</dd> 
<dt><b>relationship OBJECT</b></dt> 
<dd>The Rose::DB::Object::Metadata::Relationship object that describes the &quot;key&quot; through which the &quot;objects_by_key&quot; are fetched. This option is required.</dd> 
<dt><b>share_db BOOL</b></dt> 
<dd>If true, the db attribute of the current object is shared with all of the objects fetched. Defaults to true.</dd> 
<dt><b>query_args ARRAYREF</b></dt> 
<dd>A reference to an array of arguments added to the value of the &quot;query&quot; parameter passed to the call to &quot;manager_class&quot;'s &quot;manager_method&quot; class method.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt><b>count</b></dt> 
<dd>Creates a method that will attempt to count Rose::DB::Object-derived objects that are related to the current object through the &quot;map_class&quot;, plus any additional parameters passed to the method call. Note that this method counts the objects <i>in the database at the time of the call</i>. This may be different than the number of objects attached to the current object or otherwise in memory. <p>Since the objects counted are partially determined by the arguments passed to the method, the count is not retained. It is simply returned. Each call counts the specified objects again, even if the arguments are the same as the previous call.</p> <p>If the first argument is a reference to a hash or array, it is converted to a reference to an array (if necessary) and taken as the value of the &quot;query&quot; parameter. All arguments are passed on to the &quot;manager_class&quot;'s &quot;manager_count_method&quot; method, augmented by the mapping to the current object. Query parameters are added to the existing contents of the &quot;query&quot; parameter. Other parameters replace existing parameters if the existing values are simple scalars, or augment existing parameters if the existing values are references to hashes or arrays.</p> <p>The count may fail for several reasons. The count will not even be attempted if any of the key attributes in the current object are undefined. Instead, undef (in scalar context) or an empty list (in list context) will be returned. If the call to &quot;manager_class&quot;'s &quot;manager_count_method&quot; method returns undef, the behavior is determined by the metadata object's error_mode. If the mode is &quot;return&quot;, that false value (in scalar context) or an empty list (in list context) is returned.</p> <p>If the count succeeds, the number is returned. (If the count finds zero objects, the count will be 0. This is still considered success.)</p> </dd> 
<dt><b>find</b></dt> 
<dd>Creates a method that will attempt to fetch Rose::DB::Object-derived that are related to the current object through the &quot;map_class&quot;, plus any additional parameters passed to the method call. Since the objects fetched are partially determined by the arguments passed to the method, the list of objects is not retained. It is simply returned. Each call fetches the requested objects again, even if the arguments are the same as the previous call. <p>If the first argument is a reference to a hash or array, it is converted to a reference to an array (if necessary) and taken as the value of the &quot;query&quot; parameter. All arguments are passed on to the &quot;manager_class&quot;'s &quot;manager_method&quot; method, augmented by the mapping to the current object. Query parameters are added to the existing contents of the &quot;query&quot; parameter. Other parameters replace existing parameters if the existing values are simple scalars, or augment existing parameters if the existing values are references to hashes or arrays.</p> <p>The fetch may fail for several reasons. The fetch will not even be attempted if any of the key attributes in the current object are undefined. Instead, undef (in scalar context) or an empty list (in list context) will be returned. If the call to &quot;manager_class&quot;'s &quot;manager_method&quot; method returns false, the behavior is determined by the metadata object's error_mode. If the mode is &quot;return&quot;, that false value (in scalar context) or an empty list (in list context) is returned.</p> <p>If the fetch succeeds, a list (in list context) or a reference to the array of objects (in scalar context) is returned. (If the fetch finds zero objects, the list or array reference will simply be empty. This is still considered success.)</p> </dd> 
<dt><b>iterator</b></dt> 
<dd>Behaves just like <b>find</b> but returns an iterator rather than an array or arrayref.</dd> 
<dt><b>get_set</b></dt> 
<dd>Creates a method that will attempt to fetch Rose::DB::Object-derived objects that are related to the current object through the &quot;map_class&quot;. <p>If passed a single argument of undef, the &quot;hash_key&quot; used to store the objects is set to undef. Otherwise, the argument(s) must be a list or reference to an array containing items in one or more of the following formats:</p> </dd>
</dl> <ul> <li>An object of type &quot;class&quot;.</li> <li>A reference to a hash containing method name/value pairs.</li> <li>A single scalar primary key value.</li>
</ul> <p>The latter two formats will be used to construct an object of type &quot;class&quot;. A single primary key value is only a valid argument format if the &quot;class&quot; in question has a single-column primary key. A hash reference argument must contain sufficient information for the object to be uniquely identified.</p>
<p>The list of object is assigned to &quot;hash_key&quot;. Note that these objects are <b>not</b> added to the database. Use the &quot;get_set_now&quot; or &quot;get_set_on_save&quot; interface to do that.</p>
<p>If called with no arguments and the hash key used to store the list of objects is defined, the list (in list context) or a reference to that array (in scalar context) of objects is returned. Otherwise, the objects are fetched.</p>
<p>When fetching objects from the database, if the call to &quot;manager_class&quot;'s &quot;manager_method&quot; method returns false, that false value (in scalar context) or an empty list (in list context) is returned.</p>
<p>If the fetch succeeds, a list (in list context) or a reference to the array of objects (in scalar context) is returned. (If the fetch finds zero objects, the list or array reference will simply be empty. This is still considered success.)</p> <dl> 
<dt><b>get_set_now</b></dt> 
<dd>Creates a method that will attempt to fetch Rose::DB::Object-derived objects that are related to the current object through the &quot;map_class&quot;, and will also save objects to the database and map them to the parent object when called with arguments. The objects do not have to already exist in the database; they will be inserted if needed. <p>If passed a single argument of undef, the list of objects is set to undef, causing it to be reloaded the next time the method is called with no arguments. (Pass a reference to an empty array to cause all of the existing objects to be &quot;unmapped&quot;--that is, to have their entries in the mapping table deleted from the database.) Any pending &quot;set_on_save&quot; or &quot;add_on_save&quot; actions are discarded.</p> <p>Otherwise, the argument(s) must be a list or reference to an array containing items in one or more of the following formats:</p> </dd>
</dl> <ul> <li>An object of type &quot;class&quot;.</li> <li>A reference to a hash containing method name/value pairs.</li> <li>A single scalar primary key value.</li>
</ul> <p>The latter two formats will be used to construct an object of type &quot;class&quot;. A single primary key value is only a valid argument format if the &quot;class&quot; in question has a single-column primary key. A hash reference argument must contain sufficient information for the object to be uniquely identified.</p>
<p>The list of object is assigned to &quot;hash_key&quot;, the old entries are deleted from the mapping table in the database, and the new objects are added to the database, along with their corresponding mapping entries. Any pending &quot;set_on_save&quot; or &quot;add_on_save&quot; actions are discarded.</p>
<p>When adding each object, if the object does not already exists in the database, it will be inserted. If the object was previously loaded from or saved to the database, it will be updated. Otherwise, it will be loaded.</p>
<p>The parent object must have been loaded or saved prior to setting the list of objects. If this method is called with arguments before the object has been loaded or saved, a fatal error will occur.</p>
<p>If called with no arguments and the hash key used to store the list of objects is defined, the list (in list context) or a reference to that array (in scalar context) of objects is returned. Otherwise, the objects are fetched.</p>
<p>When fetching, if the call to &quot;manager_class&quot;'s &quot;manager_method&quot; method returns false, that false value (in scalar context) or an empty list (in list context) is returned.</p>
<p>If the fetch succeeds, a list (in list context) or a reference to the array of objects (in scalar context) is returned. (If the fetch finds zero objects, the list or array reference will simply be empty. This is still considered success.)</p> <dl> 
<dt><b>get_set_on_save</b></dt> 
<dd>Creates a method that will attempt to fetch Rose::DB::Object-derived objects that are related to the current object through the &quot;map_class&quot;, and will also save objects to the database and map them to the parent object when the &quot;parent&quot; object is saved. The objects do not have to already exist in the database; they will be inserted if needed. <p>If passed a single argument of undef, the list of objects is set to undef, causing it to be reloaded the next time the method is called with no arguments. (Pass a reference to an empty array to cause all of the existing objects to be &quot;unmapped&quot;--that is, to have their entries in the mapping table deleted from the database.) Any pending &quot;set_on_save&quot; or &quot;add_on_save&quot; actions are discarded.</p> <p>Otherwise, the argument(s) must be a list or reference to an array containing items in one or more of the following formats:</p> </dd>
</dl> <ul> <li>An object of type &quot;class&quot;.</li> <li>A reference to a hash containing method name/value pairs.</li> <li>A single scalar primary key value.</li>
</ul> <p>The latter two formats will be used to construct an object of type &quot;class&quot;. A single primary key value is only a valid argument format if the &quot;class&quot; in question has a single-column primary key. A hash reference argument must contain sufficient information for the object to be uniquely identified.</p>
<p>The list of object is assigned to &quot;hash_key&quot;. The mapping table records that mapped the old objects to the parent object are scheduled to be deleted from the database and new ones are scheduled to be added to the database when the parent is saved. Any previously pending &quot;set_on_save&quot; or &quot;add_on_save&quot; actions are discarded.</p>
<p>When adding each object when the parent is saved, if the object does not already exists in the database, it will be inserted. If the object was previously loaded from or saved to the database, it will be updated. Otherwise, it will be loaded.</p>
<p>If called with no arguments and the hash key used to store the list of objects is defined, the list (in list context) or a reference to that array (in scalar context) of objects is returned. Otherwise, the objects are fetched.</p>
<p>When fetching, if the call to &quot;manager_class&quot;'s &quot;manager_method&quot; method returns false, that false value (in scalar context) or an empty list (in list context) is returned.</p>
<p>If the fetch succeeds, a list (in list context) or a reference to the array of objects (in scalar context) is returned. (If the fetch finds zero objects, the list or array reference will simply be empty. This is still considered success.)</p> <dl> 
<dt><b>add_now</b></dt> 
<dd>Creates a method that will add to a list of Rose::DB::Object-derived objects that are related to the current object through the &quot;map_class&quot;, and will also save objects to the database and map them to the parent object. The objects do not have to already exist in the database; they will be inserted if needed. <p>This method returns the list of objects added when called in list context, and the number of objects added when called in scalar context. If one or more objects could not be added, undef (in scalar context) or an empty list (in list context) is returned and the parent object's error attribute is set.</p> <p>If passed an empty list, the method does nothing and the parent object's error attribute is set.</p> <p>If passed any arguments, the parent object must have been loaded or saved prior to adding to the list of objects. If this method is called with a non-empty list as an argument before the parent object has been loaded or saved, a fatal error will occur.</p> <p>The argument(s) must be a list or reference to an array containing items in one or more of the following formats:</p> </dd>
</dl> <ul> <li>An object of type &quot;class&quot;.</li> <li>A reference to a hash containing method name/value pairs.</li> <li>A single scalar primary key value.</li>
</ul> <p>The latter two formats will be used to construct an object of type &quot;class&quot;. A single primary key value is only a valid argument format if the &quot;class&quot; in question has a single-column primary key. A hash reference argument must contain sufficient information for the object to be uniquely identified.</p>
<p>The parent object's list of related objects is then set to undef, causing the related objects to be reloaded from the database the next time they're needed.</p> <dl> 
<dt><b>add_on_save</b></dt> 
<dd>Creates a method that will add to a list of Rose::DB::Object-derived objects that are related to the current object through the &quot;map_class&quot;, and will also save objects to the database and map them to the parent object when the &quot;parent&quot; object is saved. The objects and map records will be added to the database when the parent object is saved. The objects do not have to already exist in the database; they will be inserted if needed. <p>This method returns the list of objects to be added when called in list context, and the number of items to be added when called in scalar context.</p> <p>If passed an empty list, the method does nothing and the parent object's error attribute is set.</p> <p>Otherwise, the argument(s) must be a list or reference to an array containing items in one or more of the following formats:</p> </dd>
</dl> <ul> <li>An object of type &quot;class&quot;.</li> <li>A reference to a hash containing method name/value pairs.</li> <li>A single scalar primary key value.</li>
</ul> <p>The latter two formats will be used to construct an object of type &quot;class&quot;. A single primary key value is only a valid argument format if the &quot;class&quot; in question has a single-column primary key. A hash reference argument must contain sufficient information for the object to be uniquely identified.</p>
<p>These objects are scheduled to be added to the database and mapped to the parent object when the parent object is saved. They are also added to the parent object's current list of related objects, if the list is defined at the time of the call.</p>  <p>For a complete example of this method type in action, see the Rose::DB::Object::Metadata::Relationship::ManyToMany documentation.</p> <dl> 
<dt><b>object_by_key</b></dt> 
<dd>Create a get/set methods for a single Rose::DB::Object-derived object loaded based on a primary key formed from attributes of the current object.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt><b>class CLASS</b></dt> 
<dd>The name of the Rose::DB::Object-derived class of the object to be loaded. This option is required.</dd> 
<dt><b>foreign_key OBJECT</b></dt> 
<dd>The Rose::DB::Object::Metadata::ForeignKey object that describes the &quot;key&quot; through which the &quot;object_by_key&quot; is fetched. This (or the &quot;relationship&quot; parameter) is required when using the &quot;delete_now&quot;, &quot;delete_on_save&quot;, and &quot;get_set_on_save&quot; interfaces.</dd> 
<dt><b>hash_key NAME</b></dt> 
<dd>The key inside the hash-based object to use for the storage of the object. Defaults to the name of the method.</dd> 
<dt><b>if_not_found CONSEQUENCE</b></dt> 
<dd>This setting determines what happens when the key_columns have defined values, but the foreign object they point to is not found. Valid values for CONSEQUENCE are &quot;fatal&quot;, which will throw an exception if the foreign object is not found, and &quot;ok&quot; which will merely cause the relevant method(s) to return undef. The default is &quot;fatal&quot;.</dd> 
<dt><b>key_columns HASHREF</b></dt> 
<dd>A reference to a hash that maps column names in the current object to those of the primary key in the object to be loaded. This option is required.</dd> 
<dt><b>interface NAME</b></dt> 
<dd>Choose the interface. The default is &quot;get_set&quot;.</dd> 
<dt><b>relationship OBJECT</b></dt> 
<dd>The Rose::DB::Object::Metadata::Relationship-derived object that describes the relationship through which the object is fetched. This (or the &quot;foreign_key&quot; parameter) is required when using the &quot;delete_now&quot;, &quot;delete_on_save&quot;, and &quot;get_set_on_save&quot; interfaces.</dd> 
<dt><b>referential_integrity BOOL</b></dt> 
<dd>If true, then a fatal error will occur when a method in one of the &quot;get*&quot; interfaces is called and no related object is found. The default is determined by the referential_integrity attribute of the &quot;foreign_key&quot; object, or true if no &quot;foreign_key&quot; parameter is passed. <p>This parameter conflicts with the &quot;required&quot; parameter. Only one of the two should be passed.</p> </dd> 
<dt><b>required BOOL</b></dt> 
<dd>If true, then a fatal error will occur when a method in one of the &quot;get*&quot; interfaces is called and no related object is found. The default is determined by the required attribute of the &quot;relationship&quot; object, or true if no &quot;relationship&quot; parameter is passed. <p>This parameter conflicts with the &quot;referential_integrity&quot; parameter. Only one of the two should be passed.</p> </dd> 
<dt><b>share_db BOOL</b></dt> 
<dd>If true, the db attribute of the current object is shared with the object loaded. Defaults to true.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt><b>delete_now</b></dt> 
<dd>Deletes a Rose::DB::Object-derived object from the database based on a primary key formed from attributes of the current object. If &quot;referential_integrity&quot; or &quot;required&quot; is true, then the &quot;parent&quot; object will have all of its attributes that refer to the &quot;foreign&quot; object (except any columns that are also part of the primary key) set to null , and it will be saved into the database. This needs to be done first because a database that enforces referential integrity will not allow a row to be deleted if it is still referenced by a foreign key in another table. <p>Any previously pending &quot;get_set_on_save&quot; action is discarded.</p> <p>The entire process takes place within a transaction if the database supports it. If not currently in a transaction, a new one is started and then committed on success and rolled back on failure.</p> <p>Returns true if the foreign object was deleted successfully or did not exist in the database, false if any of the keys that refer to the foreign object were undef, and triggers the normal Rose::DB::Object error handling in the case of any other kind of failure.</p> </dd> 
<dt><b>delete_on_save</b></dt> 
<dd>Deletes a Rose::DB::Object-derived object from the database when the &quot;parent&quot; object is saved, based on a primary key formed from attributes of the current object. If &quot;referential_integrity&quot; or &quot;required&quot; is true, then the &quot;parent&quot; object will have all of its attributes that refer to the &quot;foreign&quot; object (except any columns that are also part of the primary key) set to null immediately, but the actual delete will not be done until the parent is saved. <p>Any previously pending &quot;get_set_on_save&quot; action is discarded.</p> <p>The entire process takes place within a transaction if the database supports it. If not currently in a transaction, a new one is started and then committed on success and rolled back on failure.</p> <p>Returns true if the foreign object was deleted successfully or did not exist in the database, false if any of the keys that refer to the foreign object were undef, and triggers the normal Rose::DB::Object error handling in the case of any other kind of failure.</p> </dd> 
<dt><b>get_set</b></dt> 
<dd>Creates a method that will attempt to create and load a Rose::DB::Object-derived object based on a primary key formed from attributes of the current object. <p>If passed a single argument of undef, the &quot;hash_key&quot; used to store the object is set to undef. If &quot;referential_integrity&quot; or &quot;required&quot; is true, then the columns that participate in the key are set to undef. (If any key column is part of the primary key, however, it is not set to undef.) Otherwise, the argument must be one of the following:</p> </dd>
</dl> <ul> <li>An object of type &quot;class&quot;</li> <li>A list of method name/value pairs.</li> <li>A reference to a hash containing method name/value pairs.</li> <li>A single scalar primary key value.</li>
</ul> <p>The latter three argument types will be used to construct an object of type &quot;class&quot;. A single primary key value is only valid if the &quot;class&quot; in question has a single-column primary key. A hash reference argument must contain sufficient information for the object to be uniquely identified.</p>
<p>The object is assigned to &quot;hash_key&quot; after having its &quot;key_columns&quot; set to their corresponding values in the current object.</p>
<p>If called with no arguments and the &quot;hash_key&quot; used to store the object is defined, the object is returned. Otherwise, the object is created and loaded.</p>
<p>The load may fail for several reasons. The load will not even be attempted if any of the key attributes in the current object are undefined. Instead, undef will be returned.</p>
<p>If the call to the newly created object's load method returns false, then the normal Rose::DB::Object error handling is triggered. The false value returned by the call to the load method is returned (assuming no exception was raised).</p>
<p>If the load succeeds, the object is returned.</p> <dl> 
<dt><b>get_set_now</b></dt> 
<dd>Creates a method that will attempt to create and load a Rose::DB::Object-derived object based on a primary key formed from attributes of the current object, and will also save the object to the database when called with an appropriate object as an argument. <p>If passed a single argument of undef, the &quot;hash_key&quot; used to store the object is set to undef. If &quot;referential_integrity&quot; or &quot;required&quot; is true, then the columns that participate in the key are set to undef. (If any key column is part of the primary key, however, it is not set to undef.) Otherwise, the argument must be one of the following:</p> </dd>
</dl> <ul> <li>An object of type &quot;class&quot;</li> <li>A list of method name/value pairs.</li> <li>A reference to a hash containing method name/value pairs.</li> <li>A single scalar primary key value.</li>
</ul> <p>The latter three argument types will be used to construct an object of type &quot;class&quot;. A single primary key value is only a valid argument format if the &quot;class&quot; in question has a single-column primary key. A hash reference argument must contain sufficient information for the object to be uniquely identified.</p>
<p>The object is assigned to &quot;hash_key&quot; after having its &quot;key_columns&quot; set to their corresponding values in the current object. The object is then immediately saved to the database.</p>
<p>If the object does not already exists in the database, it will be inserted. If the object was previously loaded from or saved to the database, it will be updated. Otherwise, it will be loaded.</p>
<p>The parent object must have been loaded or saved prior to setting the list of objects. If this method is called with arguments before the object has been loaded or saved, a fatal error will occur.</p>
<p>If called with no arguments and the &quot;hash_key&quot; used to store the object is defined, the object is returned. Otherwise, the object is created and loaded.</p>
<p>The load may fail for several reasons. The load will not even be attempted if any of the key attributes in the current object are undefined. Instead, undef will be returned.</p>
<p>If the call to the newly created object's load method returns false, then the normal Rose::DB::Object error handling is triggered. The false value returned by the call to the load method is returned (assuming no exception was raised).</p>
<p>If the load succeeds, the object is returned.</p> <dl> 
<dt><b>get_set_on_save</b></dt> 
<dd>Creates a method that will attempt to create and load a Rose::DB::Object-derived object based on a primary key formed from attributes of the current object, and save the object when the &quot;parent&quot; object is saved. <p>If passed a single argument of undef, the &quot;hash_key&quot; used to store the object is set to undef. If &quot;referential_integrity&quot; or &quot;required&quot; is true, then the columns that participate in the key are set to undef. (If any key column is part of the primary key, however, it is not set to undef.) Otherwise, the argument must be one of the following:</p> </dd>
</dl> <ul> <li>An object of type &quot;class&quot;</li> <li>A list of method name/value pairs.</li> <li>A reference to a hash containing method name/value pairs.</li> <li>A single scalar primary key value.</li>
</ul> <p>The latter three argument types will be used to construct an object of type &quot;class&quot;. A single primary key value is only a valid argument format if the &quot;class&quot; in question has a single-column primary key. A hash reference argument must contain sufficient information for the object to be uniquely identified.</p>
<p>The object is assigned to &quot;hash_key&quot; after having its &quot;key_columns&quot; set to their corresponding values in the current object. The object will be saved into the database when the &quot;parent&quot; object is saved. Any previously pending &quot;get_set_on_save&quot; action is discarded.</p>
<p>If the object does not already exists in the database, it will be inserted. If the object was previously loaded from or saved to the database, it will be updated. Otherwise, it will be loaded.</p>
<p>If called with no arguments and the &quot;hash_key&quot; used to store the object is defined, the object is returned. Otherwise, the object is created and loaded from the database.</p>
<p>The load may fail for several reasons. The load will not even be attempted if any of the key attributes in the current object are undefined. Instead, undef will be returned.</p>
<p>If the call to the newly created object's load method returns false, then the normal Rose::DB::Object error handling is triggered. The false value returned by the call to the load method is returned (assuming no exception was raised).</p>
<p>If the load succeeds, the object is returned.</p>  <p>Example setup:</p>

<pre>    # CLASS     DB TABLE
    # -------   --------
    # Product   products
    # Category  categories
    package Product;
    our @ISA = qw(Rose::DB::Object);
    ...
    # You will almost never call the method-maker directly
    # like this.  See the Rose::DB::Object::Metadata docs
    # for examples of more common usage.
    use Rose::DB::Object::MakeMethods::Generic
    (
      object_by_key =&gt;
      [
        category =&gt; 
        {
          interface   =&gt; 'get_set',
          class       =&gt; 'Category',
          key_columns =&gt;
          {
            # Map Product column names to Category column names
            category_id =&gt; 'id',
          },
        },
      ]
    );
    ...
</pre>
<p>Example - get_set interface:</p>

<pre>    $product = Product-&gt;new(id =&gt; 5, category_id =&gt; 99);
    # Read from the categories table
    $category = $product-&gt;category; 
    # $product-&gt;category call is roughly equivalent to:
    #
    # $cat = Category-&gt;new(id =&gt; $product-&gt;category_id
    #                      db =&gt; $prog-&gt;db);
    #
    # $ret = $cat-&gt;load;
    # return $ret  unless($ret);
    # return $cat;
    # Does not write to the db
    $product-&gt;category(Category-&gt;new(...));
    $product-&gt;save; # writes to products table only
</pre>
<p>Example - get_set_now interface:</p>

<pre>    # Read from the products table
    $product = Product-&gt;new(id =&gt; 5)-&gt;load;
    # Read from the categories table
    $category = $product-&gt;category;
    # Write to the categories table:
    # (all possible argument formats show)
    # Object argument
    $product-&gt;category(Category-&gt;new(...));
    # Primary key value
    $product-&gt;category(123); 
    # Method name/value pairs in a hashref
    $product-&gt;category(id =&gt; 123); 
    # Method name/value pairs in a hashref
    $product-&gt;category({ id =&gt; 123 }); 
    # Write to the products table
    $product-&gt;save;
</pre>
<p>Example - get_set_on_save interface:</p>

<pre>    # Read from the products table
    $product = Product-&gt;new(id =&gt; 5)-&gt;load;
    # Read from the categories table
    $category = $product-&gt;category;
    # These do not write to the db:
    # Object argument
    $product-&gt;category(Category-&gt;new(...));
    # Primary key value
    $product-&gt;category(123); 
    # Method name/value pairs in a hashref
    $product-&gt;category(id =&gt; 123); 
    # Method name/value pairs in a hashref
    $product-&gt;category({ id =&gt; 123 });
    # Write to both the products and categories tables
    $product-&gt;save;
</pre>
<p>Example - delete_now interface:</p>

<pre>    # Read from the products table
    $product = Product-&gt;new(id =&gt; 5)-&gt;load;
    # Write to both the categories and products tables
    $product-&gt;delete_category();
</pre>
<p>Example - delete_on_save interface:</p>

<pre>    # Read from the products table
    $product = Product-&gt;new(id =&gt; 5)-&gt;load;
    # Does not write to the db
    $product-&gt;delete_category(); 
    # Write to both the products and categories tables
    $product-&gt;save;
</pre> <dl> 
<dt><b>scalar</b></dt> 
<dd>Create get/set methods for scalar attributes.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt><b>default VALUE</b></dt> 
<dd>Determines the default value of the attribute.</dd> 
<dt><b>check_in ARRAYREF</b></dt> 
<dd>A reference to an array of valid values. When setting the attribute, if the new value is not equal (string comparison) to one of the valid values, a fatal error will occur.</dd> 
<dt><b>hash_key NAME</b></dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt><b>init_method NAME</b></dt> 
<dd>The name of the method to call when initializing the value of an undefined attribute. Defaults to the method name with the prefix &quot;init_&quot; added. This option implies &quot;with_init&quot;.</dd> 
<dt><b>interface NAME</b></dt> 
<dd>Choose the interface. The &quot;get_set&quot; interface is the default.</dd> 
<dt><b>length INT</b></dt> 
<dd>The maximum number of characters in the string.</dd> 
<dt><b>overflow BEHAVIOR</b></dt> 
<dd>Determines the behavior when the value is greater than the number of characters specified by the &quot;length&quot; option. Valid values for BEHAVIOR are:</dd>
</dl> <dl> 
<dt><b>fatal</b></dt> 
<dd>Throw an exception.</dd> 
<dt><b>truncate</b></dt> 
<dd>Truncate the value to the correct length.</dd> 
<dt><b>warn</b></dt> 
<dd>Print a warning message.</dd>
</dl> 
<dl> 
<dt><b>with_init BOOL</b></dt> 
<dd>Modifies the behavior of the &quot;get_set&quot; and &quot;get&quot; interfaces. If the attribute is undefined, the method specified by the &quot;init_method&quot; option is called and the attribute is set to the return value of that method.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt><b>get_set</b></dt> 
<dd>Creates a get/set method for an object attribute. When called with an argument, the value of the attribute is set. The current value of the attribute is returned.</dd> 
<dt><b>get</b></dt> 
<dd>Creates an accessor method for an object attribute that returns the current value of the attribute.</dd> 
<dt><b>set</b></dt> 
<dd>Creates a mutator method for an object attribute. When called with an argument, the value of the attribute is set. If called with no arguments, a fatal error will occur.</dd>
</dl>  <p>Example:</p>

<pre>    package MyDBObject;
    our @ISA = qw(Rose::DB::Object);
    use Rose::DB::Object::MakeMethods::Generic
    (
      scalar =&gt; 
      [
        name =&gt; { default =&gt; 'Joe' },
        type =&gt; 
        {
          with_init =&gt; 1,
          check_in  =&gt; [ qw(AA AAA C D) ],
        }
        set_type =&gt;
        {
          check_in  =&gt; [ qw(AA AAA C D) ],        
        }
      ],
    );
    sub init_type { 'C' }
    ...
    $o = MyDBObject-&gt;new(...);
    print $o-&gt;name; # Joe
    print $o-&gt;type; # C
    $o-&gt;name('Bob'); # set
    $o-&gt;type('AA');  # set
    eval { $o-&gt;type('foo') }; # fatal error: invalid value
    print $o-&gt;name, ' is ', $o-&gt;type; # get
</pre> <dl> 
<dt><b>set</b></dt> 
<dd>Create get/set methods for &quot;set&quot; attributes. A &quot;set&quot; column in a database table contains an unordered group of values. Not all databases support a &quot;set&quot; column type. Check the Rose::DB documentation for your database type.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt><b>default ARRAYREF</b></dt> 
<dd>Determines the default value of the attribute. The value should be a reference to an array.</dd> 
<dt><b>hash_key NAME</b></dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt><b>interface NAME</b></dt> 
<dd>Choose the interface. The default is &quot;get_set&quot;.</dd> 
<dt><b>values ARRAYREF</b></dt> 
<dd>A reference to an array of valid values for the set. If present, attempting to use an invalid value will cause a fatal error.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt><b>get_set</b></dt> 
<dd>Creates a get/set method for a &quot;set&quot; object attribute. A &quot;set&quot; column in a database table contains an unordered group of values. On the Perl side of the fence, an ordered list (an array) is used to store the values, but keep in mind that the order is not significant, nor is it guaranteed to be preserved. <p>When setting the attribute, the value is passed through the parse_set method of the object's db attribute.</p> <p>When saving to the database, if the attribute value is defined, the method will pass the attribute value through the format_set method of the object's db attribute before returning it.</p> <p>When not saving to the database, the method returns the set as a list in list context, or as a reference to the array in scalar context.</p> </dd> 
<dt><b>get</b></dt> 
<dd>Creates an accessor method for a &quot;set&quot; object attribute. A &quot;set&quot; column in a database table contains an unordered group of values. On the Perl side of the fence, an ordered list (an array) is used to store the values, but keep in mind that the order is not significant, nor is it guaranteed to be preserved. <p>When saving to the database, if the attribute value is defined, the method will pass the attribute value through the format_set method of the object's db attribute before returning it.</p> <p>When not saving to the database, the method returns the set as a list in list context, or as a reference to the array in scalar context.</p> </dd> 
<dt><b>set</b></dt> 
<dd>Creates a mutator method for a &quot;set&quot; object attribute. A &quot;set&quot; column in a database table contains an unordered group of values. On the Perl side of the fence, an ordered list (an array) is used to store the values, but keep in mind that the order is not significant, nor is it guaranteed to be preserved. <p>When setting the attribute, the value is passed through the parse_set method of the object's db attribute.</p> <p>When saving to the database, if the attribute value is defined, the method will pass the attribute value through the format_set method of the object's db attribute before returning it.</p> <p>When not saving to the database, the method returns the set as a list in list context, or as a reference to the array in scalar context.</p> </dd>
</dl>  <p>Example:</p>

<pre>    package Person;
    our @ISA = qw(Rose::DB::Object);
    ...
    use Rose::DB::Object::MakeMethods::Generic
    (
      set =&gt; 
      [
        'nicknames',
        'set_nicks' =&gt; { interface =&gt; 'set', hash_key =&gt; 'nicknames' },
        'parts' =&gt; { default =&gt; [ qw(arms legs) ] },
      ],
    );
    ...
    @parts = $person-&gt;parts; # ('arms', 'legs')
    $parts = $person-&gt;parts; # [ 'arms', 'legs' ]
    $person-&gt;nicknames('Jack', 'Gimpy');   # set with list
    $person-&gt;nicknames([ 'Slim', 'Gip' ]); # set with array ref
    $person-&gt;set_nicks('Jack', 'Gimpy');   # set with list
    $person-&gt;set_nicks([ 'Slim', 'Gip' ]); # set with array ref
</pre> <dl> 
<dt><b>varchar</b></dt> 
<dd>Create get/set methods for variable-length character string attributes.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt><b>default VALUE</b></dt> 
<dd>Determines the default value of the attribute.</dd> 
<dt><b>hash_key NAME</b></dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt><b>init_method NAME</b></dt> 
<dd>The name of the method to call when initializing the value of an undefined attribute. Defaults to the method name with the prefix &quot;init_&quot; added. This option implies &quot;with_init&quot;.</dd> 
<dt><b>interface NAME</b></dt> 
<dd>Choose the interface. The &quot;get_set&quot; interface is the default.</dd> 
<dt><b>length INT</b></dt> 
<dd>The maximum number of characters in the string.</dd> 
<dt><b>overflow BEHAVIOR</b></dt> 
<dd>Determines the behavior when the value is greater than the number of characters specified by the &quot;length&quot; option. Valid values for BEHAVIOR are:</dd>
</dl> <dl> 
<dt><b>fatal</b></dt> 
<dd>Throw an exception.</dd> 
<dt><b>truncate</b></dt> 
<dd>Truncate the value to the correct length.</dd> 
<dt><b>warn</b></dt> 
<dd>Print a warning message.</dd>
</dl> 
<dl> 
<dt><b>with_init BOOL</b></dt> 
<dd>Modifies the behavior of the &quot;get_set&quot; and &quot;get&quot; interfaces. If the attribute is undefined, the method specified by the &quot;init_method&quot; option is called and the attribute is set to the return value of that method.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt><b>get_set</b></dt> 
<dd>Creates a get/set accessor method for a fixed-length character string attribute. When setting, any strings longer than &quot;length&quot; will be truncated. If &quot;length&quot; is omitted, the string will be left unmodified.</dd>
</dl>  <p>Example:</p>

<pre>    package MyDBObject;
    our @ISA = qw(Rose::DB::Object);
    use Rose::DB::Object::MakeMethods::Generic
    (
      varchar =&gt; 
      [
        'name' =&gt; { length =&gt; 3 },
      ],
    );
    ...
    $o-&gt;name('John'); # truncates on set
    print $o-&gt;name;   # 'Joh'
</pre> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

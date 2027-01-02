---
title: "UR::Object::Property(3)"
name: "ur-object-property"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-object-property/"
description: "UR::Object::Property – Class representing metadata about a class property"
---

<p>UR::Object::Property – Class representing metadata about a class property</p> <h2>SYNOPSIS</h2>
<pre><code>  my $prop = UR::Object::Property-&gt;get(class_name =&gt; 'Some::Class', property_name =&gt; 'foo');
  my $class_meta = Some::Class-&gt;__meta__;
  my $prop2 = $class_meta-&gt;property_meta_for_name('foo');
  # Print out the meta-property name and its value of $prop2
  print map { " $_ : ".$prop2-&gt;$_ }
        qw(class_name property_name data_type default_value);</code></pre><h2>DESCRIPTION</h2>
<p>Instances of this class represent properties of classes. For every item mentioned in the 'has' or 'id_by' section of a class definition become Property objects.</p> <h2>INHERITANCE</h2>
<p>UR::Object::Property is a subclass of UR::Object</p> <h2>PROPERTY TYPES</h2>
<p>For this class definition: <br/> class Some::Class { <br/> has =&gt; [ <br/> other_id =&gt; { is =&gt; 'Text' }, <br/> other =&gt; { is =&gt; 'Some::Other', id_by =&gt; 'foo_id' }, <br/> bar =&gt; { via =&gt; 'other', to =&gt; 'bar' }, <br/> foos =&gt; { is =&gt; 'Some::Foo', reverse_as =&gt; 'some', is_many =&gt; 1 }, <br/> uc_other_id =&gt; { calculate_from =&gt; 'other_id', <br/> calculate_perl =&gt; 'uc($other_id)' }, <br/> ], <br/> };</p>
<p>Properties generally fall in to one of these categories:</p>
<dl> 
<dt>regular property</dt> 
<dd>A regular property of a class holds a single scalar. In this case, 'other_id' is a regular property.</dd> 
<dt>object accessor</dt> 
<dd>An object accessor property returns objects of some class. The properties of this class must link in some way with all the ID properties of the remote class (the 'is' declaration). 'other' is an object accessor property. This is how one-to-one relationships are implemented.</dd> 
<dt>via property</dt> 
<dd>When a class has some object accessor property, and it is helpful for an object to assume the value of the remote class's properties, you can set up a 'via' property. In the example above, an object of this class gets the value of its 'bar' property via the 'other' object it's linked to, from that object's 'bar' property.</dd> 
<dt>reverse as or is many property</dt> 
<dd>This is how one-to-many relationships are implemented. In this case, the Some::Foo class must have an object accessor property called 'some', and the 'foos' property will return a list of all the Some::Foo objects where their 'some' property would have returned that object.</dd> 
<dt>calculated property</dt> 
<dd>A calculated property doesn't store its data directly in the object, but when its accessor is called, the calculation code is executed.</dd>
</dl> <h2>PROPERTIES</h2>
<p>Each property has a method of the same name</p> <h3>Direct Properties</h3>
<dl> 
<dt>class_name =&gt; Text</dt> 
<dd>The name of the class this Property is attached to</dd> 
<dt>property_name =&gt; Text</dt> 
<dd>The name of the property. The pair of class_name and property name are the ID properties of UR::Object::Property</dd> 
<dt>column_name =&gt; Text</dt> 
<dd>If the class is backed by a database table, then the column this property's data comes from is stored here</dd> 
<dt>data_type =&gt; Text</dt> 
<dd>The type of data stored in this property. Corresponds to the 'is' part of a class's property definition.</dd> 
<dt>data_length =&gt; Number</dt> 
<dd>The maximum size of data stored in this property</dd> 
<dt>default_value</dt> 
<dd>For is_optional properties, the default value given when an object is created and this property is not assigned a value.</dd> 
<dt>valid_values =&gt; ARRAY</dt> 
<dd>A listref of enumerated values this property may be set to</dd> 
<dt>doc =&gt; Text</dt> 
<dd>A place for documentation about this property</dd> 
<dt>is_id =&gt; Boolean</dt> 
<dd>Indicates whether this is an ID property of the class</dd> 
<dt>is_optional =&gt; Boolean</dt> 
<dd>Indicates whether this is property may have the value undef when the object is created</dd> 
<dt>is_transient =&gt; Boolean</dt> 
<dd>Indicates whether this is property is transient?</dd> 
<dt>is_constant =&gt; Boolean</dt> 
<dd>Indicates whether this property can be changed after the object is created.</dd> 
<dt>is_mutable =&gt; Boolean</dt> 
<dd>Indicates this property can be changed via its accessor. Properties cannot be both constant and mutable</dd> 
<dt>is_volatile =&gt; Boolean</dt> 
<dd>Indicates this property can be changed by a mechanism other than its normal accessor method. Signals are not emitted even when it does change via its normal accessor method.</dd> 
<dt>is_classwide =&gt; Boolean</dt> 
<dd>Indicates this property's storage is shared among all instances of the class. When the value is changed for one instance, that change is effective for all instances.</dd> 
<dt>is_delegated =&gt; Boolean</dt> 
<dd>Indicates that the value for this property is not stored in the object directly, but is delegated to another object or class.</dd> 
<dt>is_calculated =&gt; Boolean</dt> 
<dd>Indicates that the value for this property is not a part of the object'd data directly, but is calculated in some way.</dd> 
<dt>is_transactional =&gt; Boolean</dt> 
<dd>Indicates the changes to the value of this property is tracked by a Context's transaction and can be rolled back if necessary.</dd> 
<dt>is_abstract =&gt; Boolean</dt> 
<dd>Indicates this property exists in a base class, but must be overridden in a derived class.</dd> 
<dt>is_concrete =&gt; Boolean</dt> 
<dd>Antonym for is_abstract. Properties cannot be both is_abstract and is_concrete,</dd> 
<dt>is_final =&gt; Boolean</dt> 
<dd>Indicates this property cannot be overridden in a derived class.</dd> 
<dt>is_deprecated =&gt; Boolean</dt> 
<dd>Indicates this property's use is deprecated. It has no effect in the use of the property in any way, but is useful in documentation.</dd> 
<dt>implied_by =&gt; Text</dt> 
<dd>If this property is created as a result of another property's existence, implied_by is the name of that other property. This can happen in the case where an object accessor property is defined  <pre>  has =&gt; [ 
      foo =&gt; { is =&gt; 'Some::Other', id_by =&gt; 'foo_id' },
  ],
    </pre> <p>Here, the 'foo' property requires another property called 'foo_id', which is not explicitly declared. In this case, the Property named foo_id will have its implied_by set to 'foo'.</p> </dd> 
<dt>id_by =&gt; ARRAY</dt> 
<dd>In the case of an object accessor property, this is the list of properties in this class that link to the ID properties in the remote class.</dd> 
<dt>reverse_as =&gt; Text</dt> 
<dd>Defines the linking property name in the remote class in the case of an is_many relationship</dd> 
<dt>via =&gt; Text</dt> 
<dd>For a via-type property, indicates which object accessor to go through.</dd> 
<dt>to =&gt; Text</dt> 
<dd>For a via-type property, indicates the property name in the remote class to get its value from. The default value is the same as property_name</dd> 
<dt>where =&gt; ARRAY</dt> 
<dd>Supplies additional filters for indirect properties. For example:  <pre>  foos =&gt; { is =&gt; 'Some::Foo', reverse_as =&gt; 'some', is_many =&gt; 1 },
  blue_foos =&gt; { via =&gt; 'foos', where =&gt; [ color =&gt; 'blue' ] },
    </pre> <p>Would create a property 'blue_foos' which returns only the related Some::Foo objects that have 'blue' color.</p> </dd> 
<dt>calculate_from =&gt; ARRAY</dt> 
<dd>For calculated properties, this is a list of other property names the calculation is based on</dd> 
<dt>calculate_perl =&gt; Text</dt> 
<dd>For calculated properties, a string containing Perl code. Any properties mentioned in calculate_from will exist in the code's scope at run time as scalars of the same name.</dd> 
<dt>class_meta =&gt; UR::Object::Type</dt> 
<dd>Returns the class metaobject of the class this property belongs to</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>via_property_meta</dt> 
<dd>For via/to delegated properties, return the property meta in the same class this property delegates through</dd> 
<dt>to_property_meta</dt> 
<dd>For via/to delegated properties, return the property meta on the foreign class that this property delegates to</dd>
</dl> <h2>SEE ALSO</h2>
<p>UR::Object::Type, UR::Object::Type::Initializer, UR::Object</p>

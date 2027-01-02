---
title: "Class::Meta::Type(3)"
name: "class-meta-type"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-meta-type/"
description: "Class::Meta::Type – Data type validation and accessor building."
---

<p>Class::Meta::Type – Data type validation and accessor building.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::TypeDef;
  use strict;
  use Class::Meta::Type;
  use IO::Socket;
  my $type = Class::Meta::Type-&gt;add(
      key  =&gt; 'io_socket',
      desc =&gt; 'IO::Socket object',
      name =&gt; 'IO::Socket Object'
  );</code></pre><h2>DESCRIPTION</h2>
<p>This class stores the various data types us ed by &quot;Class::Meta&quot;. It manages all aspects of data type validation and method creation. New data types can be added to Class::Meta::Type by means of the add() constructor. This is useful for creating custom types for your Class::Meta-built classes.</p>
<p><b>Note:</b>This class manages the most advanced features of &quot;Class::Meta&quot;. Before deciding to create your own accessor closures as described in <b>add()</b>, you should have a thorough working knowledge of how Class::Meta works, and have studied the <b>add()</b> method carefully. Simple data type definitions such as that shown in the SYNOPSIS, on the other hand, are encouraged.</p> <h2>CONSTRUCTORS</h2> <h3>new</h3>
<pre>  my $type = Class::Meta::Type-&gt;new($key);
</pre>
<p>Returns the data type definition for an existing data type. The definition will be looked up by the $key argument. Use add() to specify new types. If no data type exists for a given key, but &quot;Class::Meta-&gt;for_key&quot; returns a Class::Meta::Class object for that key, then new() will implicitly call add() to create add a new type corresponding to that class. This makes it easy to use any Class::Meta class as a data type.</p>
<p>Other data types can be added by means of the add() constructor, or by simply &quot;use&quot;ing one or more of the following modules:</p>
<dl> 
<dt>Class::Meta::Types::Perl</dt> 

</dl> <dl> 
<dt>scalar</dt> 
 
<dt>scalarref</dt> 
 
<dt>array</dt> 
 
<dt>hash</dt> 
 
<dt>code</dt> 

</dl> 
<dl> 
<dt>Class::Meta::Types::String</dt> 

</dl> <dl> 
<dt>string</dt> 

</dl> 
<dl> 
<dt>Class::Meta::Types::Boolean</dt> 

</dl> <dl> 
<dt>boolean</dt> 

</dl> 
<dl> 
<dt>Class::Meta::Types::Numeric</dt> 

</dl> <dl> 
<dt>whole</dt> 
 
<dt>integer</dt> 
 
<dt>decimal</dt> 
 
<dt>real</dt> 
 
<dt>float</dt> 

</dl> 
<p>Read the documentation for the individual modules for details on their data types.</p> <h3>add</h3>
<pre>  my $type = Class::Meta::Type-&gt;add(
      key  =&gt; 'io_socket',
      name =&gt; 'IO::Socket Object',
      desc =&gt; 'IO::Socket object'
  );
</pre>
<p>Creates a new data type definition and stores it for future use. Use this constructor to add new data types to meet the needs of your class. The named parameter arguments are:</p>
<dl> 
<dt>key</dt> 
<dd>Required. The key with which the data type can be looked up in the future via a call to new(). Note that the key will be used case-insensitively, so &quot;foo&quot;, &quot;Foo&quot;, and &quot;FOO&quot; are equivalent, and the key must be unique.</dd> 
<dt>name</dt> 
<dd>Required. The name of the data type. This should be formatted for display purposes, and indeed, Class::Meta will often use it in its own exceptions.</dd> 
<dt>check</dt> 
<dd>Optional. Specifies how to validate the value of an attribute of this type. The check parameter can be specified in any of the following ways:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>As a code reference. When Class::Meta executes this code reference, it will pass in the value to check, the object for which the attribute will be set, and the Class::Meta::Attribute object describing the attribute. If the attribute is a class attribute, then the second argument will not be an object, but a hash reference with two keys:</dd>
</dl> <dl> 
<dt>$name</dt> 
<dd>The existing value for the attribute is stored under the attribute name.</dd> 
<dt>__pkg</dt> 
<dd>The name of the package to which the attribute is being assigned.</dd>
</dl> <p>If the new value is not the proper value for your custom data type, the code reference should throw an exception. Here's an example; it's the code reference used by &quot;string&quot; data type, which you can add to Class::Meta::Type simply by using Class::Meta::Types::String:</p>

<pre>  check =&gt; sub {
      my $value = shift;
      return unless defined $value &amp;&amp; ref $value;
      require Carp;
      our @CARP_NOT = qw(Class::Meta::Attribute);
      Carp::croak(&quot;Value '$value' is not a valid string&quot;);
  }
</pre>
<p>Here's another example. This code reference might be used to make sure that a new value is always greater than the existing value.</p>

<pre>  check =&gt; sub {
      my ($new_val, $obj, $attr) = @_;
      # Just return if the new value is greater than the old value.
      return if defined $new_val &amp;&amp; $new_val &gt; $_[1]-&gt;{$_[2]-&gt;get_name};
      require Carp;
      our @CARP_NOT = qw(Class::Meta::Attribute);
      Carp::croak(&quot;Value '$new_val' is not greater than '$old_val'&quot;);
  }
</pre> <ul> <li>As an array reference. All items in this array reference must be code references that perform checks on a value, as specified above.</li> <li>As a string. In this case, Class::Meta::Type assumes that your data type identifies a particular object type. Thus it will use the string to construct a validation code reference for you. For example, if you wanted to create a data type for IO::Socket objects, pass the string 'IO::Socket' to the check parameter and Class::Meta::Type will use the code reference returned by class_validation_generator() to generate the validation checks. If you'd like to specify an alternative class validation code generator, pass one to the class_validation_generator() class method. Or pass in a code reference or array reference of code reference as just described to use your own validator once.</li>
</ul> <p>Note that if the &quot;check&quot; parameter is not specified, there will never be any validation of your custom data type. And yes, there may be times when you want this -- The default &quot;scalar&quot; and &quot;boolean&quot; data types, for example, have no checks.</p> <dl> 
<dt>builder</dt> 
<dd>Optional. This parameter specifies the accessor builder for attributes of this type. The &quot;builder&quot; parameter can be any of the following values:</dd>
</dl> <dl> 
<dt>&quot;default&quot;</dt> 
<dd>The string 'default' uses Class::Meta::Type's default accessor building code, provided by Class::Meta::AccessorBuilder. This is the default value, of course.</dd> 
<dt>&quot;affordance&quot;</dt> 
<dd>The string 'default' uses Class::Meta::Type's affordance accessor building code, provided by Class::Meta::AccessorBuilder::Affordance. Affordance accessors provide two accessors for an attribute, a &quot;get_*&quot; accessor and a &quot;set_*&quot; mutator. See Class::Meta::AccessorBuilder::Affordance for more information.</dd> 
<dt>&quot;semi-affordance&quot;</dt> 
<dd>The string 'default' uses Class::Meta::Type's semi-affordance accessor building code, provided by Class::Meta::AccessorBuilder::SemiAffordance. Semi-affordance accessors differ from affordance accessors in that they do not prepend &quot;get_&quot; to the accessor. So for an attribute &quot;foo&quot;, the accessor would be named foo() and the mutator named set_foo(). See Class::Meta::AccessorBuilder::SemiAffordance for more information.</dd> 
<dt>A Package Name</dt> 
<dd>Pass in the name of a package that contains the functions build(), build_attr_get(), and build_attr_set(). These functions will be used to create the necessary accessors for an attribute. See Custom Accessor Building for details on creating your own accessor builders.</dd>
</dl>  <h2>CLASS METHODS</h2> <h3>default_builder</h3>
<pre>  my $default_builder = Class::Meta::Type-&gt;default_builder;
  Class::Meta::Type-&gt;default_builder($default_builder);
</pre>
<p>Get or set the default builder class attribute. The value can be any one of the values specified for the &quot;builder&quot; parameter to <b>add()</b>. The value set in this attribute will be used for the &quot;builder&quot; parameter to to <b>add()</b> when none is explicitly passed. Defaults to &quot;default&quot;.</p> <h3>class_validation_generator</h3>
<pre>  my $gen = Class::Meta::Type-&gt;class_validation_generator;
  Class::Meta::Type-&gt;class_validation_generator( sub {
      my ($pkg, $name) = @_;
      return sub {
          die &quot;'$pkg' is not a valid $name&quot;
            unless UNIVERSAL::isa($pkg, $name);
      };
  });
</pre>
<p>Gets or sets a code reference that will be used to generate the validation checks for class data types. That is to say, it will be used when a string is passed to the &quot;checks&quot; parameter to &lt;<b>add()</b>&gt; to generate the validation checking code for data types that are objects. By default, it will generate a validation checker like this:</p>

<pre>  sub {
      my $value = shift;
      return if UNIVERSAL::isa($value, 'IO::Socket')
      require Carp;
      our @CARP_NOT = qw(Class::Meta::Attribute);
      Carp::croak(&quot;Value '$value' is not a IO::Socket object&quot;);
  };
</pre>
<p>But if you'd like to specify an alternate validation check generator--perhaps you'd like to throw exception objects rather than use Carp--just pass a code reference to this class method. The code reference should expect two arguments: the data type value to be validated, and the string passed via the &quot;checks&quot; parameter to add(). It should return a code reference or array of code references that validate the value. For example, you might want to do something like this to throw exception objects:</p>

<pre>  use Exception::Class('MyException');
  Class::Meta::Type-&gt;class_validation_generator( sub {
      my ($pkg, $type) = @_;
      return [ sub {
          my ($value, $object, $attr) = @_;
          MyException-&gt;throw(&quot;Value '$value' is not a valid $type&quot;)
            unless UNIVERSAL::isa($value, $pkg);
      } ];
  });
</pre>
<p>But if the default object data type validator is good enough for you, don't worry about it.</p> <h2>INTERFACE</h2> <h3>Instance Methods</h3>
<p><i>key</i></p>

<pre>  my $key = $type-&gt;key;
</pre>
<p>Returns the key name for the type.</p>
<p><i>name</i></p>

<pre>  my $name = $type-&gt;name;
</pre>
<p>Returns the type name.</p>
<p><i>check</i></p>

<pre>  my $checks = $type-&gt;check;
  my @checks = $type-&gt;check;
</pre>
<p>Returns an array reference or list of the data type validation code references for the data type.</p>
<p><i>build</i></p>
<p>This is a protected method, designed to be called only by the Class::Meta::Attribute class or a subclass of Class::Meta::Attribute. It creates accessors for the class that the Class::Meta::Attribute object is a part of by calling out to the build() method of the accessor builder class.</p>
<p>Although you should never call this method directly, subclasses of Class::Meta::Type may need to override its behavior.</p>
<p><i>make_attr_set</i></p>
<p>This is a protected method, designed to be called only by the Class::Meta::Attribute class or a subclass of Class::Meta::Attribute. It returns a reference to the attribute set accessor (mutator) created by the call to build(), and usable as an indirect attribute accessor by the Class::Meta::Attribute set() method.</p>
<p>Although you should never call this method directly, subclasses of Class::Meta::Type may need to override its behavior.</p>
<p><i>make_attr_get</i></p>
<p>This is a protected method, designed to be called only by the Class::Meta::Attribute class or a subclass of Class::Meta::Attribute. It returns a reference to the attribute get accessor created by the call to build(), and usable as an indirect attribute accessor by the Class::Meta::Attribute get() method.</p>
<p>Although you should never call this method directly, subclasses of Class::Meta::Type may need to override its behavior.</p> <h2>CUSTOM DATA TYPES</h2>
<p>Creating custom data types can be as simple as calling add() and passing in the name of a class for the &quot;check&quot; parameter. This is especially useful when you just need to create attributes that contain objects of a particular type, and you're happy with the accessors that Class::Meta will create for you. For example, if you needed a data type for a DateTime object, you can set it up--complete with validation of the data type, like this:</p>

<pre>  my $type = Class::Meta::Type-&gt;add(
      key   =&gt; 'datetime',
      check =&gt; 'DateTime',
      desc  =&gt; 'DateTime object',
      name  =&gt; 'DateTime Object'
  );
</pre>
<p>From then on, you can create attributes of the type &quot;datetime&quot; without any further work. If you wanted to use affordance accessors, you'd simply add the requisite &quot;builder&quot; attribute:</p>

<pre>  my $type = Class::Meta::Type-&gt;add(
      key     =&gt; 'datetime',
      check   =&gt; 'DateTime',
      builder =&gt; 'affordance',
      desc    =&gt; 'DateTime object',
      name    =&gt; 'DateTime Object'
  );
</pre>
<p>The same goes for using semi-affordance accessors.</p>
<p>Other than that, adding other data types is really a matter of the judicious use of the &quot;check&quot; parameter. Ultimately, all attributes are scalar values. Whether they adhere to a particular data type depends entirely on the validation code references passed via &quot;check&quot;. For example, if you wanted to create a &quot;range&quot; attribute with only the allowed values 1-5, you could do it like this:</p>

<pre>  my $range_chk = sub {
      my $value = shift;
      die &quot;Value is not a number&quot; unless $value =~ /^[1..5]$/;
  };
  my $type = Class::Meta::Type-&gt;add(
      key   =&gt; 'range',
      check =&gt; $range_chk,
      desc  =&gt; 'Pick a number between 1 and 5',
      name  =&gt; 'Range (1-5)'
  );
</pre>
<p>Of course, the above value validator will throw an exception with the line number from which &quot;die&quot; is called. Even better is to use Carp to throw an error with the file and line number of the client code:</p>

<pre>  my $range_chk = sub {
      my $value = shift;
      return if $value =~ /^[1..5]$/;
      require Carp;
      our @CARP_NOT = qw(Class::Meta::Attribute);
      Carp::croak(&quot;Value is not a number&quot;);
  };
</pre>
<p>The &quot;our @CARP_NOT&quot; line prevents the context from being thrown from within Class::Meta::Attribute, which is useful if you make use of that class' set() method.</p> <h3>Custom Accessor Building</h3>
<p>Class::Meta also allows you to craft your own accessors. Perhaps you'd prefer to use a StudlyCaps affordance accessor standard. In that case, you'll need to create your own module that builds accessors. I recommend that you study Class::Meta::AccessorBuilder and Class::Meta::AccessorBuilder::Affordance before taking on creating your own.</p>
<p>Custom accessor building modules must have three functions.</p>
<p><i>build</i></p>
<p>The build() function creates and installs the actual accessor methods in a class. It should expect the following arguments:</p>

<pre>  sub build {
      my ($class, $attribute, $create, @checks) = @_;
      # ...
  }
</pre>
<p>These are:</p>
<dl> 
<dt>$class</dt> 
<dd>The name of the class into which the accessors are to be installed.</dd> 
<dt>$attribute</dt> 
<dd>A Class::Meta::Attribute object representing the attribute for which accessors are to be created. Use it to determine what types of accessors to create (read-only, write-only, or read/write, class or object), and to add checks for required constraints and accessibility (if the attribute is private, trusted, or protected).</dd> 
<dt>$create</dt> 
<dd>The value of the &quot;create&quot; parameter passed to Class::Meta::Attribute when the attribute object was created. Use this argument to determine what type of accessor(s) to create. See Class::Meta::Attribute for the possible values for this argument.</dd> 
<dt>@checks</dt> 
<dd>A list of one or more data type validation code references. Use these in any accessors that set attribute values to check that the new value has a valid value.</dd>
</dl>
<p>See Class::Meta::AccessorBuilder for example attribute creation functions.</p>
<p><i>build_attr_get and build_attr_set</i></p>
<p>The build_attr_get() and build_attr_set() functions take a single argument, a Class::Meta::Attribute object, and return code references that either represent the corresponding methods, or that call the appropriate accessor methods to get and set an attribute, respectively. The code references will be used by Class::Meta::Attribute's get() and set() methods to get and set attribute values. Again, see Class::Meta::AccessorBuilder for examples before creating your own.</p> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/class-meta/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/class-meta/issues/&gt; or by sending mail to bug-Class-Meta@rt.cpan.org &lt;mailto:bug-Class-Meta@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>SEE ALSO</h2>
<p>Other classes of interest within the Class::Meta distribution include:</p>
<dl> 
<dt>Class::Meta</dt> 
<dd>This class contains most of the documentation you need to get started with Class::Meta.</dd> 
<dt>Class::Meta::Attribute</dt> 
<dd>This class manages Class::Meta class attributes, all of which are based on data types.</dd>
</dl>
<p>These modules provide some data types to get you started:</p>
<dl> 
<dt>Class::Meta::Types::Perl</dt> 
 
<dt>Class::Meta::Types::String</dt> 
 
<dt>Class::Meta::Types::Boolean</dt> 
 
<dt>Class::Meta::Types::Numeric</dt> 

</dl>
<p>The modules that Class::Meta comes with for creating accessors are:</p>
<dl> 
<dt>Class::Meta::AccessorBuilder</dt> 
<dd>Standard Perl-style accessors.</dd> 
<dt>Class::Meta::AccessorBuilder::Affordance</dt> 
<dd>Affordance accessors--that is, explicit and independent get and set accessors.</dd> 
<dt>Class::Meta::AccessorBuilder::SemiAffordance</dt> 
<dd>Semi-affordance accessors--that is, independent get and set accessors with an explicit set accessor.</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

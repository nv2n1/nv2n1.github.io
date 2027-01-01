---
title: "Class::MOP::Attribute(3)"
name: "class-mop-attribute"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mop-attribute/"
description: "Class::MOP::Attribute – Attribute Meta Object"
---

<p>Class::MOP::Attribute – Attribute Meta Object</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  Class::MOP::Attribute-&gt;new(
      foo =&gt; (
          accessor  =&gt; 'foo',           # dual purpose get/set accessor
          predicate =&gt; 'has_foo',       # predicate check for defined-ness
          init_arg  =&gt; '-foo',          # class-&gt;new will look for a -foo key
          default   =&gt; 'BAR IS BAZ!'    # if no -foo key is provided, use this
      )
  );
  Class::MOP::Attribute-&gt;new(
      bar =&gt; (
          reader    =&gt; 'bar',           # getter
          writer    =&gt; 'set_bar',       # setter
          predicate =&gt; 'has_bar',       # predicate check for defined-ness
          init_arg  =&gt; ':bar',          # class-&gt;new will look for a :bar key
                                        # no default value means it is undef
      )
  );</code></pre><h2>DESCRIPTION</h2>
<p>The Attribute Protocol is almost entirely an invention of &quot;Class::MOP&quot;. Perl 5 does not have a consistent notion of attributes. There are so many ways in which this is done, and very few (if any) are easily discoverable by this module.</p>
<p>With that said, this module attempts to inject some order into this chaos, by introducing a consistent API which can be used to create object attributes.</p> <h2>METHODS</h2> <h3>Creation</h3>
<dl> 
<dt><b>Class::MOP::Attribute-&gt;new($name, ?%options)</b></dt> 
<dd>An attribute must (at the very least), have a $name. All other %options are added as key-value pairs.</dd>
</dl> <ul> <li>init_arg <p>This is a string value representing the expected key in an initialization hash. For instance, if we have an &quot;init_arg&quot; value of &quot;-foo&quot;, then the following code will Just Work.</p>  <pre>  MyClass-&gt;meta-&gt;new_object( -foo =&gt; 'Hello There' );
    </pre> <p>If an init_arg is not assigned, it will automatically use the attribute's name. If &quot;init_arg&quot; is explicitly set to &quot;undef&quot;, the attribute cannot be specified during initialization.</p> </li> <li>builder <p>This provides the name of a method that will be called to initialize the attribute. This method will be called on the object after it is constructed. It is expected to return a valid value for the attribute.</p> </li> <li>default <p>This can be used to provide an explicit default for initializing the attribute. If the default you provide is a subroutine reference, then this reference will be called <i>as a method</i> on the object.</p> <p>If the value is a simple scalar (string or number), then it can be just passed as is. However, if you wish to initialize it with a HASH or ARRAY ref, then you need to wrap that inside a subroutine reference:</p>  <pre>  Class::MOP::Attribute-&gt;new(
      'foo' =&gt; (
          default =&gt; sub { [] },
      )
  );
  # or ...
  Class::MOP::Attribute-&gt;new(
      'foo' =&gt; (
          default =&gt; sub { {} },
      )
  );
    </pre> <p>If you wish to initialize an attribute with a subroutine reference itself, then you need to wrap that in a subroutine as well:</p>  <pre>  Class::MOP::Attribute-&gt;new(
      'foo' =&gt; (
          default =&gt; sub {
              sub { print &quot;Hello World&quot; }
          },
      )
  );
    </pre> <p>And lastly, if the value of your attribute is dependent upon some other aspect of the instance structure, then you can take advantage of the fact that when the &quot;default&quot; value is called as a method:</p>  <pre>  Class::MOP::Attribute-&gt;new(
      'object_identity' =&gt; (
          default =&gt; sub { Scalar::Util::refaddr( $_[0] ) },
      )
  );
    </pre> <p>Note that there is no guarantee that attributes are initialized in any particular order, so you cannot rely on the value of some other attribute when generating the default.</p> </li> <li>initializer <p>This option can be either a method name or a subroutine reference. This method will be called when setting the attribute's value in the constructor. Unlike &quot;default&quot; and &quot;builder&quot;, the initializer is only called when a value is provided to the constructor. The initializer allows you to munge this value during object construction.</p> <p>The initializer is called as a method with three arguments. The first is the value that was passed to the constructor. The second is a subroutine reference that can be called to actually set the attribute's value, and the last is the associated &quot;Class::MOP::Attribute&quot; object.</p> <p>This contrived example shows an initializer that sets the attribute to twice the given value.</p>  <pre>  Class::MOP::Attribute-&gt;new(
      'doubled' =&gt; (
          initializer =&gt; sub {
              my ( $self, $value, $set, $attr ) = @_;
              $set-&gt;( $value * 2 );
          },
      )
  );
    </pre> <p>Since an initializer can be a method name, you can easily make attribute initialization use the writer:</p>  <pre>  Class::MOP::Attribute-&gt;new(
      'some_attr' =&gt; (
          writer      =&gt; 'some_attr',
          initializer =&gt; 'some_attr',
      )
  );
    </pre> <p>Your writer (actually, a wrapper around the writer, using method modifications) will need to examine @_ and determine under which context it is being called:</p>  <pre>  around 'some_attr' =&gt; sub {
      my $orig = shift;
      my $self = shift;
      # $value is not defined if being called as a reader
      # $setter and $attr are only defined if being called as an initializer
      my ($value, $setter, $attr) = @_;
      # the reader behaves normally
      return $self-&gt;$orig if not @_;
      # mutate $value as desired
      # $value = &lt;something($value);
      # if called as an initializer, set the value and we're done
      return $setter-&gt;($row) if $setter;
      # otherwise, call the real writer with the new value
      $self-&gt;$orig($row);
  };
    </pre> </li>
</ul> <p>The &quot;accessor&quot;, &quot;reader&quot;, &quot;writer&quot;, &quot;predicate&quot; and &quot;clearer&quot; options all accept the same parameters. You can provide the name of the method, in which case an appropriate default method will be generated for you. Or instead you can also provide hash reference containing exactly one key (the method name) and one value. The value should be a subroutine reference, which will be installed as the method itself.</p>
<ul> <li>accessor <p>An &quot;accessor&quot; is a standard Perl-style read/write accessor. It will return the value of the attribute, and if a value is passed as an argument, it will assign that value to the attribute.</p> <p>Note that &quot;undef&quot; is a legitimate value, so this will work:</p>  <pre>  $object-&gt;set_something(undef);
    </pre> </li> <li>reader <p>This is a basic read-only accessor. It returns the value of the attribute.</p> </li> <li>writer <p>This is a basic write accessor, it accepts a single argument, and assigns that value to the attribute.</p> <p>Note that &quot;undef&quot; is a legitimate value, so this will work:</p>  <pre>  $object-&gt;set_something(undef);
    </pre> </li> <li>predicate <p>The predicate method returns a boolean indicating whether or not the attribute has been explicitly set.</p> <p>Note that the predicate returns true even if the attribute was set to a false value (0 or &quot;undef&quot;).</p> </li> <li>clearer <p>This method will uninitialize the attribute. After an attribute is cleared, its &quot;predicate&quot; will return false.</p> </li> <li>definition_context <p>Mostly, this exists as a hook for the benefit of Moose.</p> <p>This option should be a hash reference containing several keys which will be used when inlining the attribute's accessors. The keys should include &quot;line&quot;, the line number where the attribute was created, and either &quot;file&quot; or &quot;description&quot;.</p> <p>This information will ultimately be used when eval'ing inlined accessor code so that error messages report a useful line and file name.</p> </li>
</ul> 
<dl> 
<dt><b>$attr</b><b>-&gt;clone(%options)</b></dt> 
<dd>This clones the attribute. Any options you provide will override the settings of the original attribute. You can change the name of the new attribute by passing a &quot;name&quot; key in %options.</dd>
</dl> <h3>Informational</h3>
<p>These are all basic read-only accessors for the values passed into the constructor.</p>
<dl> 
<dt><b>$attr</b><b>-&gt;name</b></dt> 
<dd>Returns the attribute's name.</dd> 
<dt><b>$attr</b><b>-&gt;accessor</b></dt> 
 
<dt><b>$attr</b><b>-&gt;reader</b></dt> 
 
<dt><b>$attr</b><b>-&gt;writer</b></dt> 
 
<dt><b>$attr</b><b>-&gt;predicate</b></dt> 
 
<dt><b>$attr</b><b>-&gt;clearer</b></dt> 
<dd>The &quot;accessor&quot;, &quot;reader&quot;, &quot;writer&quot;, &quot;predicate&quot;, and &quot;clearer&quot; methods all return exactly what was passed to the constructor, so it can be either a string containing a method name, or a hash reference.</dd> 
<dt><b>$attr</b><b>-&gt;initializer</b></dt> 
<dd>Returns the initializer as passed to the constructor, so this may be either a method name or a subroutine reference.</dd> 
<dt><b>$attr</b><b>-&gt;init_arg</b></dt> 
 
<dt><b>$attr</b><b>-&gt;is_default_a_coderef</b></dt> 
 
<dt><b>$attr</b><b>-&gt;builder</b></dt> 
 
<dt><b>$attr</b><b>-&gt;default($instance)</b></dt> 
<dd>The $instance argument is optional. If you don't pass it, the return value for this method is exactly what was passed to the constructor, either a simple scalar or a subroutine reference. <p>If you <i>do</i> pass an $instance and the default is a subroutine reference, then the reference is called as a method on the $instance and the generated value is returned.</p> </dd> 
<dt><b>$attr</b><b>-&gt;slots</b></dt> 
<dd>Return a list of slots required by the attribute. This is usually just one, the name of the attribute. <p>A slot is the name of the hash key used to store the attribute in an object instance.</p> </dd> 
<dt><b>$attr</b><b>-&gt;get_read_method</b></dt> 
 
<dt><b>$attr</b><b>-&gt;get_write_method</b></dt> 
<dd>Returns the name of a method suitable for reading or writing the value of the attribute in the associated class. <p>If an attribute is read- or write-only, then these methods can return &quot;undef&quot; as appropriate.</p> </dd> 
<dt><b>$attr</b><b>-&gt;has_read_method</b></dt> 
 
<dt><b>$attr</b><b>-&gt;has_write_method</b></dt> 
<dd>This returns a boolean indicating whether the attribute has a <i>named</i> read or write method.</dd> 
<dt><b>$attr</b><b>-&gt;get_read_method_ref</b></dt> 
 
<dt><b>$attr</b><b>-&gt;get_write_method_ref</b></dt> 
<dd>Returns the subroutine reference of a method suitable for reading or writing the attribute's value in the associated class. These methods always return a subroutine reference, regardless of whether or not the attribute is read- or write-only.</dd> 
<dt><b>$attr</b><b>-&gt;insertion_order</b></dt> 
<dd>If this attribute has been inserted into a class, this returns a zero based index regarding the order of insertion.</dd>
</dl> <h3>Informational predicates</h3>
<p>These are all basic predicate methods for the values passed into &quot;new&quot;.</p>
<dl> 
<dt><b>$attr</b><b>-&gt;has_accessor</b></dt> 
 
<dt><b>$attr</b><b>-&gt;has_reader</b></dt> 
 
<dt><b>$attr</b><b>-&gt;has_writer</b></dt> 
 
<dt><b>$attr</b><b>-&gt;has_predicate</b></dt> 
 
<dt><b>$attr</b><b>-&gt;has_clearer</b></dt> 
 
<dt><b>$attr</b><b>-&gt;has_initializer</b></dt> 
 
<dt><b>$attr</b><b>-&gt;has_init_arg</b></dt> 
<dd>This will be <i>false</i> if the &quot;init_arg&quot; was set to &quot;undef&quot;.</dd> 
<dt><b>$attr</b><b>-&gt;has_default</b></dt> 
<dd>This will be <i>false</i> if the &quot;default&quot; was set to &quot;undef&quot;, since &quot;undef&quot; is the default &quot;default&quot; anyway.</dd> 
<dt><b>$attr</b><b>-&gt;has_builder</b></dt> 
 
<dt><b>$attr</b><b>-&gt;has_insertion_order</b></dt> 
<dd>This will be <i>false</i> if this attribute has not be inserted into a class</dd>
</dl> <h3>Value management</h3>
<p>These methods are basically &quot;back doors&quot; to the instance, and can be used to bypass the regular accessors, but still stay within the MOP.</p>
<p>These methods are not for general use, and should only be used if you really know what you are doing.</p>
<dl> 
<dt><b>$attr</b><b>-&gt;initialize_instance_slot($meta_instance, </b><b>$instance</b><b>, </b><b>$params</b><b>)</b></dt> 
<dd>This method is used internally to initialize the attribute's slot in the object $instance. <p>The $params is a hash reference of the values passed to the object constructor.</p> <p>It's unlikely that you'll need to call this method yourself.</p> </dd> 
<dt><b>$attr</b><b>-&gt;set_value($instance, </b><b>$value</b><b>)</b></dt> 
<dd>Sets the value without going through the accessor. Note that this works even with read-only attributes.</dd> 
<dt><b>$attr</b><b>-&gt;set_raw_value($instance, </b><b>$value</b><b>)</b></dt> 
<dd>Sets the value with no side effects such as a trigger. <p>This doesn't actually apply to Class::MOP attributes, only to subclasses.</p> </dd> 
<dt><b>$attr</b><b>-&gt;set_initial_value($instance, </b><b>$value</b><b>)</b></dt> 
<dd>Sets the value without going through the accessor. This method is only called when the instance is first being initialized.</dd> 
<dt><b>$attr</b><b>-&gt;get_value($instance)</b></dt> 
<dd>Returns the value without going through the accessor. Note that this works even with write-only accessors.</dd> 
<dt><b>$attr</b><b>-&gt;get_raw_value($instance)</b></dt> 
<dd>Returns the value without any side effects such as lazy attributes. <p>Doesn't actually apply to Class::MOP attributes, only to subclasses.</p> </dd> 
<dt><b>$attr</b><b>-&gt;has_value($instance)</b></dt> 
<dd>Return a boolean indicating whether the attribute has been set in $instance. This how the default &quot;predicate&quot; method works.</dd> 
<dt><b>$attr</b><b>-&gt;clear_value($instance)</b></dt> 
<dd>This will clear the attribute's value in $instance. This is what the default &quot;clearer&quot; calls. <p>Note that this works even if the attribute does not have any associated read, write or clear methods.</p> </dd>
</dl> <h3>Class association</h3>
<p>These methods allow you to manage the attributes association with the class that contains it. These methods should not be used lightly, nor are they very magical, they are mostly used internally and by metaclass instances.</p>
<dl> 
<dt><b>$attr</b><b>-&gt;associated_class</b></dt> 
<dd>This returns the Class::MOP::Class with which this attribute is associated, if any.</dd> 
<dt><b>$attr</b><b>-&gt;attach_to_class($metaclass)</b></dt> 
<dd>This method stores a weakened reference to the $metaclass object internally. <p>This method does not remove the attribute from its old class, nor does it create any accessors in the new class.</p> <p>It is probably best to use the Class::MOP::Class &quot;add_attribute&quot; method instead.</p> </dd> 
<dt><b>$attr</b><b>-&gt;detach_from_class</b></dt> 
<dd>This method removes the associate metaclass object from the attribute it has one. <p>This method does not remove the attribute itself from the class, or remove its accessors.</p> <p>It is probably best to use the Class::MOP::Class &quot;remove_attribute&quot; method instead.</p> </dd>
</dl> <h3>Attribute Accessor generation</h3>
<dl> 
<dt><b>$attr</b><b>-&gt;accessor_metaclass</b></dt> 
<dd>Accessor methods are generated using an accessor metaclass. By default, this is Class::MOP::Method::Accessor. This method returns the name of the accessor metaclass that this attribute uses.</dd> 
<dt><b>$attr</b><b>-&gt;associate_method($method)</b></dt> 
<dd>This associates a Class::MOP::Method object with the attribute. Typically, this is called internally when an attribute generates its accessors.</dd> 
<dt><b>$attr</b><b>-&gt;associated_methods</b></dt> 
<dd>This returns the list of methods which have been associated with the attribute.</dd> 
<dt><b>$attr</b><b>-&gt;install_accessors</b></dt> 
<dd>This method generates and installs code for the attribute's accessors. It is typically called from the Class::MOP::Class &quot;add_attribute&quot; method.</dd> 
<dt><b>$attr</b><b>-&gt;remove_accessors</b></dt> 
<dd>This method removes all of the accessors associated with the attribute. <p>This does not currently remove methods from the list returned by &quot;associated_methods&quot;.</p> </dd> 
<dt><b>$attr</b><b>-&gt;inline_get</b></dt> 
 
<dt><b>$attr</b><b>-&gt;inline_set</b></dt> 
 
<dt><b>$attr</b><b>-&gt;inline_has</b></dt> 
 
<dt><b>$attr</b><b>-&gt;inline_clear</b></dt> 
<dd>These methods return a code snippet suitable for inlining the relevant operation. They expect strings containing variable names to be used in the inlining, like '$self' or '$_[1]'.</dd>
</dl> <h3>Introspection</h3>
<dl> 
<dt><b>Class::MOP::Attribute-&gt;meta</b></dt> 
<dd>This will return a Class::MOP::Class instance for this class. <p>It should also be noted that Class::MOP will actually bootstrap this module by installing a number of attribute meta-objects into its metaclass.</p> </dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

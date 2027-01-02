---
title: "Class::Meta(3)"
name: "class-meta"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-meta/"
description: "Class::Meta – Class automation, introspection, and data validation"
---

<p>Class::Meta – Class automation, introspection, and data validation</p> <h2>SYNOPSIS</h2>
<p>Generate a class:</p><pre><code>  package MyApp::Thingy;
  use strict;
  use Class::Meta;
  BEGIN {
      # Create a Class::Meta object for this class.
      my $cm = Class::Meta-&gt;new(
          key          =&gt; 'thingy',
          default_type =&gt; 'string',
      );
      # Add a constructor.
      $cm-&gt;add_constructor(
          name   =&gt; 'new',
          create =&gt; 1,
      );
      # Add a couple of attributes with generated methods.
      $cm-&gt;add_attribute(
          name     =&gt; 'uuid',
          authz    =&gt; 'READ',
          required =&gt; 1,
          default  =&gt; sub { Data::UUID-&gt;new-&gt;create_str },
      );
      $cm-&gt;add_attribute(
          name     =&gt; 'name',
          is       =&gt; 'string',
          default  =&gt; undef,
      );
      $cm-&gt;add_attribute(
          name    =&gt; 'age',
          is      =&gt; 'integer',
          default =&gt; undef,
      );
      # Add a custom method.
      $cm-&gt;add_method(
          name =&gt; 'chk_pass',
          view =&gt; 'PUBLIC',
          code =&gt; sub { ... },
      );
      $cm-&gt;build;
  }
  sub chck_pass { ... }</code></pre><p>Or use Class::Meta::Express for a more pleasant declarative syntax (highly recommended!):</p><pre><code>  package MyApp::Thingy;
  use strict;
  use Class::Meta::Express;
  class {
      meta thingy =&gt; ( default_type =&gt; 'string' );
      ctor 'new';
      has  uuid =&gt; (
        authz    =&gt; 'READ',
        required =&gt; 1,
        default =&gt; sub { Data::UUID-&gt;new-&gt;create_str },
      );
      has name =&gt; ( required =&gt; 1         );
      has age  =&gt; ( is       =&gt; 'integer' );
      method chk_pass =&gt; sub { ... }
  };</code></pre><p>Now isn't that nicer? Then use the class:</p><pre><code>  use MyApp::Thingy;
  my $thingy = MyApp::Thingy-&gt;new( id =&gt; 19 );
  print "ID: ", $thingy-&gt;id, $/;
  $thingy-&gt;name('Larry');
  print "Name: ", $thingy-&gt;name, $/;
  $thingy-&gt;age(42);
  print "Age: ", $thingy-&gt;age, $/;</code></pre><p>Or make use of the introspection API:</p><pre><code>  use MyApp::Thingy;
  my $class = MyApp::Thingy-&gt;my_class;
  my $thingy;
  print "Examining object of class ", $class-&gt;package, $/;
  print "\nConstructors:\n";
  for my $ctor ($class-&gt;constructors) {
      print "  o ", $ctor-&gt;name, $/;
      $thingy = $ctor-&gt;call($class-&gt;package);
  }
  print "\nAttributes:\n";
  for my $attr ($class-&gt;attributes) {
      print "  o ", $attr-&gt;name, " =&gt; ", $attr-&gt;get($thingy), $/;
      if ($attr-&gt;authz &gt;= Class::Meta::SET &amp;&amp; $attr-&gt;type eq 'string') {
          $attr-&gt;get($thingy, 'hey there!');
          print "    Changed to: ", $attr-&gt;get($thingy), $/;
      }
  }
  print "\nMethods:\n";
  for my $meth ($class-&gt;methods) {
      print "  o ", $meth-&gt;name, $/;
      $meth-&gt;call($thingy);
  }</code></pre><h2>DESCRIPTION</h2>
<p>Class::Meta provides an interface for automating the creation of Perl classes with attribute data type validation. It differs from other such modules in that it includes an introspection API that can be used as a unified interface for all Class::Meta-generated classes. In this sense, it is an implementation of the &quot;Facade&quot; design pattern.</p> <h2>USAGE</h2>
<p>Before we get to the introspection API, let's take a look at how to create classes with Class::Meta. Unlike many class automation modules for Perl, the classes that Class::Meta builds do not inherit from Class::Meta. This frees you from any dependencies on the interfaces that such a base class might compel. For example, you can create whatever constructors you like, and name them whatever you like.</p>
<p>First of all, you really want to be using Class::Meta::Express to declare your Class::Meta classes. It provides a much more pleasant class declaration experience than Class::Meta itself does. But since its functions support many of the same arguments as the declaration methods described here, it's worth it to skim the notes here, as well. Or if you're just a masochist and want to use the Class::Meta interface itself, well, read on!</p>
<p>I recommend that you create your Class::Meta classes in a &quot;BEGIN&quot; block. Although this is not strictly necessary, it helps ensure that the classes you're building are completely constructed and ready to go by the time compilation has completed. Creating classes with Class::Meta is easy, using the Class::Meta object oriented interface. Here is an example of a very simple class:</p>

<pre>  package MyApp::Dog;
  use strict;
  use Class::Meta;
  use Class::Meta::Types::Perl;
  BEGIN {
      # Create a Class::Meta object for this class.
      my $cm = Class::Meta-&gt;new( key =&gt; 'dog' );
      # Add a constructor.
      $cm-&gt;add_constructor(
          name   =&gt; 'new',
          create =&gt; 1,
      );
      # Add an attribute.
      $cm-&gt;add_attribute(
          name =&gt; 'tail',
          type =&gt; 'scalar',
      );
      # Add a custom method.
      $cm-&gt;add_method( name =&gt; 'wag' );
      $cm-&gt;build;
  }
  sub wag {
      my $self = shift;
      print &quot;Wagging &quot;, $self-&gt;tail;
  }
</pre>
<p>This simple example shows of the construction of all three types of objects supported by Class::Meta: constructors, attributes, and methods. Here's how it does it:</p>
<ul> <li>First we load Class::Meta and Class::Meta::Types::Perl. The latter module creates data types that can be used for attributes, including a &quot;scalar&quot; data type.</li> <li>Second, we create a Class::Meta object. It's okay to create it within the &quot;BEGIN&quot; block, as it won't be needed beyond that. All Class::Meta classes have a &quot;key&quot; that uniquely identifies them across an application. If none is provided, the class name will be used, instead.</li> <li>Next, we create a Class::Meta::Constructor object to describe a constructor method for the class. The &quot;create&quot; parameter to the add_constructor() method tells Class::Meta to create the constructor named &quot;new()&quot;.</li> <li>Then we call add_attribute() to create a single attribute, &quot;tail&quot;. This is a simple scalar attribute, meaning that any scalar value can be stored in it. Class::Meta will create a Class::Meta::Attribute object that describes this attribute, and will also shortly create accessor methods for the attribute.</li> <li>The add_method() method constructs a Class::Meta::Method object to describe any methods written for the class. In this case, we've told Class::Meta that there will be a wag() method.</li> <li>And finally, we tell Class::Meta to build the class. This is the point at which all constructors and accessor methods will be created in the class. In this case, these include the new() constructor and a tail() accessor for the &quot;tail&quot; attribute. And finally, Class::Meta will install another method, my_class(). This method will return a Class::Meta::Class object that describes the class, and provides the complete introspection API.</li>
</ul>
<p>Thus, the class the above code creates has this interface:</p>

<pre>  sub my_class;
  sub new;
  sub tail;
  sub wag;
</pre> <h3>Data Types</h3>
<p>By default, Class::Meta loads no data types. If you attempt to create an attribute without creating or loading the appropriate data type, you will get an error.</p>
<p>But I didn't want to leave you out in the cold, so I created a whole bunch of data types to get you started. Any of these will automatically be loaded by Class::Meta if it is used to create an attribute. They can also be loaded simply by &quot;use&quot;ing the appropriate module. The modules are:</p>
<dl> 
<dt>Class::Meta::Types::Perl</dt> 
<dd>Typical Perl data types.</dd>
</dl> <dl> 
<dt>scalar</dt> 
<dd>Any scalar value.</dd> 
<dt>scalarref</dt> 
<dd>A scalar reference.</dd> 
<dt>array</dt> 
 
<dt>arrayref</dt> 
<dd>An array reference.</dd> 
<dt>hash</dt> 
 
<dt>hashref</dt> 
<dd>A hash reference.</dd> 
<dt>code</dt> 
 
<dt>coderef</dt> 
 
<dt>closure</dt> 
<dd>A code reference.</dd>
</dl> 
<dl> 
<dt>Class::Meta::Types::String</dt> 

</dl> <dl> 
<dt>string</dt> 
<dd>Attributes of this type must contain a string value. Essentially, this means anything other than a reference.</dd>
</dl> 
<dl> 
<dt>Class::Meta::Types::Boolean</dt> 

</dl> <dl> 
<dt>boolean</dt> 
 
<dt>bool</dt> 
<dd>Attributes of this type store a boolean value. Implementation-wise, this means either a 1 or a 0.</dd>
</dl> 
<dl> 
<dt>Class::Meta::Types::Numeric</dt> 
<dd>These data types are validated by the functions provided by Data::Types.</dd>
</dl> <dl> 
<dt>whole</dt> 
<dd>A whole number.</dd> 
<dt>integer</dt> 
<dd>An integer.</dd> 
<dt>decimal</dt> 
<dd>A decimal number.</dd> 
<dt>real</dt> 
<dd>A real number.</dd> 
<dt>float</dt> 
<dd>a floating point number.</dd>
</dl> 
<p>Other data types may be added in the future. See the individual data type modules for more information.</p> <h3>Accessors</h3>
<p>Class::Meta supports the creation of three different types of attribute accessors: typical Perl single-method accessors, &quot;affordance&quot; accessors, and &quot;semi-affordance&quot; accessors. The single accessors are named for their attributes, and typically tend to look like this:</p>

<pre>  sub tail {
      my $self = shift;
      return $self-&gt;{tail} unless @_;
      return $self-&gt;{tail} = shift;
  }
</pre>
<p>Although this can be an oversimplification if the data type has associated validation checks.</p>
<p>Affordance accessors provide at up to two accessors for every attribute: One to set the value and one to retrieve the value. They tend to look like this:</p>

<pre>  sub get_tail { shift-&gt;{tail} }
  sub set_tail { shift-&gt;{tail} = shift }
</pre>
<p>These accessors offer a bit less overhead than the traditional Perl accessors, in that they don't have to check whether they're called to get or set a value. They also have the benefit of creating a psychological barrier to misuse. Since traditional Perl accessors <i>can</i> be created as read-only or write-only accessors, one can't tell just by looking at them which is the case. The affordance accessors make this point moot, as they make clear what their purpose is.</p>
<p>Semi-affordance accessors are similar to affordance accessors in that they provide at least two accessors for every attribute. However, the accessor that fetches the value is named for the attribute. Thus, they tend to look like this:</p>

<pre>  sub tail { shift-&gt;{tail} }
  sub set_tail { shift-&gt;{tail} = shift }
</pre>
<p>To get Class::Meta's data types to create affordance accessors, simply pass the string &quot;affordance&quot; to them when you load them:</p>

<pre>  use Class::Meta::Types::Perl 'affordance';
</pre>
<p>Likewise, to get them to create semi-affordance accessors, pass the string &quot;semi-affordance&quot;:</p>

<pre>  use Class::Meta::Types::Perl 'semi-affordance';
</pre>
<p>The boolean data type is the only one that uses a slightly different approach to the creation of affordance accessors: It creates three of them. Assuming you're creating a boolean attribute named &quot;alive&quot;, it will create these accessors:</p>

<pre>  sub is_alive      { shift-&gt;{alive} }
  sub set_alive_on  { shift-&gt;{alive} = 1 }
  sub set_alive_off { shift-&gt;{alive} = 0 }
</pre>
<p>Incidentally, I stole the term &quot;affordance&quot; from Damian Conway's &quot;Object Oriented Perl,&quot; pp 83-84, where he borrows it from Donald Norman.</p>
<p>See Class::Meta::Type for details on creating new data types.</p> <h3>Introspection API</h3>
<p>Class::Meta provides four classes the make up the introspection API for Class::Meta-generated classes. Those classes are:</p>
<p><i>Class::Meta::Class</i></p>
<p>Describes the class. Each Class::Meta-generated class has a single constructor object that can be retrieved by calling a class' my_class() class method. Using the Class::Meta::Class object, you can get access to all of the other objects that describe the class. The relevant methods are:</p>
<dl> 
<dt>constructors</dt> 
<dd>Provides access to all of the Class::Meta::Constructor objects that describe the class' constructors, and provide indirect access to those constructors.</dd> 
<dt>attributes</dt> 
<dd>Provides access to all of the Class::Meta::Attribute objects that describe the class' attributes, and provide methods for indirectly getting and setting their values.</dd> 
<dt>methods</dt> 
<dd>Provides access to all of the Class::Meta::Method objects that describe the class' methods, and provide indirect execution of those constructors.</dd>
</dl>
<p><i>Class::Meta::Constructor</i></p>
<p>Describes a class constructor. Typically a class will have only a single constructor, but there could be more, and client code doesn't necessarily know its name. Class::Meta::Constructor objects resolve these issues by describing all of the constructors in a class. The most useful methods are:</p>
<dl> 
<dt>name</dt> 
<dd>Returns the name of the constructor, such as &quot;new&quot;.</dd> 
<dt>call</dt> 
<dd>Calls the constructor on an object, passing in the arguments passed to call() itself.</dd>
</dl>
<p><i>Class::Meta::Attribute</i></p>
<p>Describes a class attribute, including its name and data type. Attribute objects are perhaps the most useful Class::Meta objects, in that they can provide a great deal of information about the structure of a class. The most interesting methods are:</p>
<dl> 
<dt>name</dt> 
<dd>Returns the name of the attribute.</dd> 
<dt>type</dt> 
<dd>Returns the name of the attribute's data type.</dd> 
<dt>required</dt> 
<dd>Returns true if the attribute is required to have a value.</dd> 
<dt>once</dt> 
<dd>Returns true if the attribute value can be set to a defined value only once.</dd> 
<dt>set</dt> 
<dd>Sets the value of an attribute on an object.</dd> 
<dt>get</dt> 
<dd>Returns the value of an attribute on an object.</dd>
</dl>
<p><i>Class::Meta::Method</i></p>
<p>Describes a method of a class, including its name and context (class vs. instance). The relevant methods are:</p>
<dl> 
<dt>name</dt> 
<dd>The method name.</dd> 
<dt>context</dt> 
<dd>The context of the method indicated by a value corresponding to either Class::Meta::OBJECT or Class::Meta::CLASS.</dd> 
<dt>call</dt> 
<dd>Calls the method, passing in the arguments passed to call() itself.</dd>
</dl>
<p>Consult the documentation of the individual classes for a complete description of their interfaces.</p> <h2>INTERFACE</h2> <h3>Class Methods</h3>
<p><i>default_error_handler</i></p>

<pre>  Class::Meta-&gt;default_error_handler($code);
  my $default_error_handler = Class::Meta-&gt;default_error_handler;
</pre>
<p>Sets the default error handler for Class::Meta classes. If no &quot;error_handler&quot; attribute is passed to new, then this error handler will be associated with the new class. The default default error handler uses Carp::croak() to handle errors.</p>
<p>Note that if other modules are using Class::Meta that they will use your default error handler unless you reset the default error handler to its original value before loading them.</p>
<p><i>handle_error</i></p>

<pre>  Class::Meta-&gt;handle_error($err);
</pre>
<p>Uses the code reference returned by default_error_handler() to handle an error. Used internally Class::Meta classes when no Class::Meta::Class object is available. Probably not useful outside of Class::Meta unless you're creating your own accessor generation class. Use the handle_error() instance method in Class::Meta::Class, instead.</p>
<p><i>for_key</i></p>

<pre>  my $class = Class::Meta-&gt;for_key($key);
</pre>
<p>Returns the Class::Meta::Class object for a class by its key name. This can be useful in circumstances where the key has been used to track a class, and you need to get a handle on that class. With the class package name, you can of course simply call &quot;$pkg-&gt;my_class&quot;; this method is the solution for getting the class object for a class key.</p>
<p><i>keys</i></p>

<pre>  my @keys = Class::Meta-&gt;keys;
</pre>
<p>Returns the keys for all Class::Meta::Class objects. The order of keys is not guaranteed. In scalar context, this method returns an array reference containing the keys.</p>
<p><i>clear</i></p>

<pre>  Class::Meta-&gt;clear;
  Class::Meta-&gt;clear($key);
</pre>
<p>Called without arguments, &quot;clear&quot; will remove all Class::Meta::Class objects from memory. Called with an argument, &quot;clear&quot; attempts to remove only that key from memory. Calling it with a non-existent key is a no-op.</p>
<p>In general, you probably won't want to use this method, except perhaps in tests, when you might need to do funky things with your classes.</p> <h3>Constructors</h3>
<p><i>new</i></p>

<pre>  my $cm = Class::Meta-&gt;new( key =&gt; $key );
</pre>
<p>Constructs and returns a new Class::Meta object that can then be used to define and build the complete interface of a class. Many of the supported parameters values will default to values specified for the most immediate Class::Meta-built parent class, if any. The supported parameters are:</p>
<dl> 
<dt>package</dt> 
<dd>The package that defines the class. Defaults to the package of the code that calls new().</dd> 
<dt>key</dt> 
<dd>A key name that uniquely identifies a class within an application. Defaults to the value of the &quot;package&quot; parameter if not specified.</dd> 
<dt>name</dt> 
<dd>The human name to use for the class. Defaults to the value of &quot;key&quot; with underscores replaced with spaces and each word capitalized by the &quot;ucfirst&quot; operator. So &quot;foo&quot; will become &quot;Foo&quot; and &quot;contact_type&quot; will become &quot;Contact Type&quot;.</dd> 
<dt>abstract</dt> 
<dd>A boolean indicating whether the class being defined is an abstract class. An abstract class, also known as a &quot;virtual&quot; class, is not intended to be used directly. No objects of an abstract class should every be created. Instead, classes that inherit from an abstract class must be implemented.</dd> 
<dt>default_type</dt> 
<dd>A data type to use for attributes added to the class with no explicit data type. See &quot;Data Types&quot; for some possible values for this parameter. Inheritable from parent class.</dd> 
<dt>trust</dt> 
<dd>An array reference of key names or packages that are trusted by the class.  <pre>  trust =&gt; ['Foo::Bar', 'Foo::Bat'],
    </pre> <p>Trusted packages and the classes that inherit from them can retrieve trusted attributes and methods of the class. Trusted packages need not be Class::Meta classes. Trusted classes do not include the declaring class by default, so if you want the class that declares an attribute to be able to use trusted attribute accessors, be sure to include it in the list of trusted packages:</p>  <pre>  trust =&gt; [__PACKAGE__, 'Foo::Bar', 'Foo::Bat'],
    </pre> <p>If you need to trust a single class, you may pass in the key name or package of that class rather than an array reference:</p>  <pre>  trust =&gt; 'Foo::Bar',
    </pre> </dd> 
<dt>class_class</dt> 
<dd>The name of a class that inherits from Class::Meta::Class to be used to create all of the class objects for the class. Defaults to Class::Meta::Class. Inheritable from parent class.</dd> 
<dt>constructor_class</dt> 
<dd>The name of a class that inherits from Class::Meta::Constructor to be used to create all of the constructor objects for the class. Defaults to Class::Meta::Constructor. Inheritable from parent class.</dd> 
<dt>attribute_class</dt> 
<dd>The name of a class that inherits from Class::Meta::Attribute to be used to create all of the attribute objects for the class. Defaults to Class::Meta::Attribute. Inheritable from parent class.</dd> 
<dt>method_class</dt> 
<dd>The name of a class that inherits from Class::Meta::Method to be used to create all of the method objects for the class. Defaults to Class::Meta::Method. Inheritable from parent class.</dd> 
<dt>error_handler</dt> 
<dd>A code reference that will be used to handle errors thrown by the methods created for the new class. Defaults to the value returned by &quot;Class::Meta-&gt;default_error_handler&quot;. Inheritable from parent class.</dd>
</dl>
<p><i>add_constructor</i></p>

<pre>  $cm-&gt;add_constructor(
      name   =&gt; 'construct',
      create =&gt; 1,
  );
</pre>
<p>Creates and returns a Class::Meta::Constructor object that describes a constructor for the class. The supported parameters are:</p>
<dl> 
<dt>name</dt> 
<dd>The name of the constructor. The name must consist of only alphanumeric characters or &quot;_&quot;. Required.</dd> 
<dt>create</dt> 
<dd>When true, Class::Meta::Constructor will automatically create and install a constructor named for the &quot;name&quot; parameter. Defaults to true unless &quot;code&quot; is passed. In general you won't need to specify this parameter unless you've written your own constructor in the package, in which case you'll want to specify &quot;create =&gt; 0&quot;.</dd> 
<dt>label</dt> 
<dd>A label for the constructor. Generally used for displaying its name in a user interface. Optional.</dd> 
<dt>desc</dt> 
<dd>A description of the constructor. Possibly useful for displaying help text in a user interface. Optional.</dd> 
<dt>code</dt> 
<dd>You can implicitly define the constructor in your class by passing a code reference via the &quot;code&quot; parameter. Once build() is called, Kinetic::Meta::Constructor will install the constructor into the package for which the Class::Meta object was defined, and with the name specified via the &quot;name&quot; parameter. Note that if the constructor view is PRIVATE or PROTECTED, the constructor will be wrapped in extra code to constrain the view. Optional.</dd> 
<dt>view</dt> 
<dd>The visibility of the constructor. The possible values are defined by the following constants:</dd>
</dl> <dl> 
<dt>Class::Meta::PUBLIC</dt> 
<dd>Can be used by any client.</dd> 
<dt>Class::Meta::PRIVATE</dt> 
<dd>Can only be used by the declaring class.</dd> 
<dt>Class::Meta::TRUSTED</dt> 
<dd>Can only be used by the classes specified by the &quot;trust&quot; parameter to new().</dd> 
<dt>Class::Meta::PROTECTED</dt> 
<dd>Can only be used by the declaring class or by classes that inherit from it.</dd>
</dl> <p>Defaults to Class::Meta::PUBLIC if not defined. You can also use strings aliases to the above constants, although the constant values will actually be stored in the Class::Meta::Constructor object, rather than the string. The supported strings are &quot;PUBLIC&quot;, &quot;PRIVATE&quot;, &quot;TRUSTED&quot;, and &quot;PROTECTED&quot;.</p> <dl> 
<dt>caller</dt> 
<dd>A code reference that calls the constructor. Defaults to a code reference that calls a method with the name provided by the &quot;name&quot; attribute on the class being defined.</dd>
</dl>
<p>If Class::Meta creates the constructor, it will be a simple parameter-list constructor, wherein attribute values can be passed as a list of attribute-name/value pairs, e.g.:</p>

<pre>  my $thingy = MyApp::Thingy-&gt;new(
      name =&gt; 'Larry',
      age  =&gt; 32,
  );
</pre>
<p>Required attributes must have a value passed to the constructor, with one exception: You can pass an optional subroutine reference as the last argument to the constructor. After all parameter values and default values have been set on the object, but before any exceptions are thrown for undefined required attributes, the constructor will execute this subroutine reference, passing in the object being constructed as the sole argument. So, for example, if &quot;name&quot; is required but, for some reason, could not be set before constructing the object, you could set it like so:</p>

<pre>  my $thingy = MyApp::Thingy-&gt;new(
      age  =&gt; 32,
      sub {
          my $thingy = shift;
          # age and attributes with default values are already set.
          my $name = calculate_name( $thingy );
          $thingy-&gt;name($name);
      },
  );
</pre>
<p>This allows developers to have a scope-limited context in which to work before required constraints are enforced.</p>
<p><i>add_attribute</i></p>

<pre>  $cm-&gt;add_attribute(
      name =&gt; 'tail',
      type =&gt; 'scalar',
  );
</pre>
<p>Creates and returns a Class::Meta::Attribute object that describes an attribute of the class. The supported parameters are:</p>
<dl> 
<dt>name</dt> 
<dd>The name of the attribute. The name must consist of only alphanumeric characters or &quot;_&quot;. Required.</dd> 
<dt>type</dt> 
 
<dt>is</dt> 
<dd>The data type of the attribute. See &quot;Data Types&quot; for some possible values for this parameter. If the type name corresponds to a data type in a package in the Class::Meta::Types name space, that package will automatically be loaded and configured with Perl-style accessors, so that the data type can simply be used. If both &quot;type&quot; and &quot;is&quot; are passed, &quot;is&quot; will be used. Required unless the class was declared with a &quot;default_type&quot;.</dd> 
<dt>required</dt> 
<dd>A boolean value indicating whether the attribute is required to have a value. Defaults to false.</dd> 
<dt>once</dt> 
<dd>A boolean value indicating whether the attribute can be set to a defined value only once. Defaults to false.</dd> 
<dt>label</dt> 
<dd>A label for the attribute. Generally used for displaying its name in a user interface. Optional.</dd> 
<dt>desc</dt> 
<dd>A description of the attribute. Possibly useful for displaying help text in a user interface. Optional.</dd> 
<dt>view</dt> 
<dd>The visibility of the attribute. See the description of the &quot;view&quot; parameter to &quot;add_constructor&quot; for a description of its value.</dd> 
<dt>authz</dt> 
<dd>The authorization of the attribute. This value indicates whether it is read-only, write-only, read/write, or inaccessible. The possible values are defined by the following constants:</dd>
</dl> <dl> 
<dt>Class::Meta::READ</dt> 
 
<dt>Class::Meta::WRITE</dt> 
 
<dt>Class::Meta::RDWR</dt> 
 
<dt>Class::Meta::NONE</dt> 

</dl> <p>Defaults to Class::Meta::RDWR if not defined. You can also use strings aliases to the above constants, although the constant values will actually be stored in the Class::Meta::Attribute object, rather than the string. The supported strings are &quot;READ&quot;, &quot;WRITE&quot;, &quot;RDWR&quot;, and &quot;NONE&quot;.</p> <dl> 
<dt>create</dt> 
<dd>Indicates what type of accessor or accessors are to be created for the attribute.</dd>
</dl> <dl> 
<dt>Class::Meta::GET</dt> 
<dd>Create read-only accessor(s).</dd> 
<dt>Class::Meta::SET</dt> 
<dd>Create write-only accessor(s).</dd> 
<dt>Class::Meta::GETSET</dt> 
<dd>Create read/write accessor(s).</dd> 
<dt>Class::Meta::NONE</dt> 
<dd>Create no accessors.</dd>
</dl> <p>You can also use strings aliases to the above constants, although the constant values will actually be stored in the Class::Meta::Attribute object, rather than the string. The supported strings are &quot;GET&quot;, &quot;SET&quot;, &quot;GETSET&quot;, and &quot;NONE&quot;.</p>
<p>If not unspecified, the value of the &quot;create&quot; parameter will correspond to the value of the &quot;authz&quot; parameter like so:</p>

<pre>  authz       create
  ------------------
  READ   =&gt;   GET
  WRITE  =&gt;   SET
  RDWR   =&gt;   GETSET
  NONE   =&gt;   NONE
</pre>
<p>The &quot;create&quot; parameter differs from the &quot;authz&quot; parameter in case you've taken it upon yourself to create some accessors, and therefore don't need Class::Meta to do so. For example, if you were using standard Perl-style accessors, and needed to do something a little different by coding your own accessor, you'd specify it like this:</p>

<pre>  $cm-&gt;add_attribute(
      name   =&gt; $name,
      type   =&gt; $type,
      authz  =&gt; Class::Meta::RDWR,
      create =&gt; Class::Meta::NONE
  );
</pre>
<p>Just be sure that your custom accessor compiles before you call &quot;$cm-&gt;build&quot; so that Class::Meta::Attribute can get a handle on it for its get() and/or set() methods.</p> <dl> 
<dt>context</dt> 
<dd>The context of the attribute. This indicates whether it's a class attribute or an object attribute. The possible values are defined by the following constants:</dd>
</dl> <dl> 
<dt>Class::Meta::CLASS</dt> 
 
<dt>Class::Meta::OBJECT</dt> 

</dl> <p>You can also use strings aliases to the above constants, although the constant values will actually be stored in the Class::Meta::Attribute object, rather than the string. The supported strings are &quot;CLASS&quot;, and &quot;OBJECT&quot;.</p> <dl> 
<dt>default</dt> 
<dd>The default value for the attribute, if any. This may be either a literal value or a code reference that will be executed to generate a default value.</dd> 
<dt>override</dt> 
<dd>If an attribute being added to a class has the same name as an attribute in a parent class, Class::Meta will normally throw an exception. However, in some cases you might want to override an attribute in a parent class to change its properties. In such a case, pass a true value to the &quot;override&quot; parameter to override the attribute and avoid the exception.</dd>
</dl>
<p><i>add_method</i></p>

<pre>  $cm-&gt;add_method( name =&gt; 'wag' );
</pre>
<p>Creates and returns a Class::Meta::Method object that describes a method of the class. The supported parameters are:</p>
<dl> 
<dt>name</dt> 
<dd>The name of the method. The name must consist of only alphanumeric characters or &quot;_&quot;.</dd> 
<dt>label</dt> 
<dd>A label for the method. Generally used for displaying its name in a user interface. Optional.</dd> 
<dt>desc</dt> 
<dd>A description of the method. Possibly useful for displaying help text in a user interface. Optional.</dd> 
<dt>view</dt> 
<dd>The visibility of the method. See the description of the &quot;view&quot; parameter to &quot;add_constructor&quot; for a description of its value. Class::Meta only enforces the &quot;view&quot; if the &quot;code&quot; parameter is used to define the method body. Otherwise, it's up to the class implementation itself to do the job.</dd> 
<dt>code</dt> 
<dd>You can implicitly define the method in your class by passing a code reference via the &quot;code&quot; parameter. Once build() is called, Kinetic::Meta::Method will install the method into the package for which the Class::Meta object was defined, and with the name specified via the &quot;name&quot; parameter. If the &quot;view&quot; is anything other than PUBLIC, it will be enforced.</dd> 
<dt>context</dt> 
<dd>The context of the method. This indicates whether it's a class method or an object method. See the description of the &quot;context&quot; parameter to &quot;add_attribute&quot; for a description of its value.</dd> 
<dt>caller</dt> 
<dd>A code reference that calls the method. This code reference will be be used by the call() method of Class::Meta::Method to execute the method on behalf of an object. Defaults to a code reference that calls a method with the name provided by the &quot;name&quot; attribute on the class being defined.</dd> 
<dt>args</dt> 
<dd>A description of the arguments to the method. This can be anything you like, but I recommend something like a string for a single argument, an array reference for a list of arguments, or a hash reference for parameter arguments.</dd> 
<dt>returns</dt> 
<dd>A string describing the return value or values of the method.</dd>
</dl> <h3>Instance Methods</h3>
<p><i>class</i></p>

<pre>  my $class = $cm-&gt;class;
</pre>
<p>Returns the instance of the Class::Meta::Class object that will be used to provide the introspection API for the class being generated.</p>
<p><i>build</i></p>

<pre>  $cm-&gt;build;
</pre>
<p>Builds the class defined by the Class::Meta object, including the my_class() class method, and all requisite constructors and accessors.</p> <h2>JUSTIFICATION</h2>
<p>One might argue that there are already too many class automation and parameter validation modules on CPAN. And one would be right. They range from simple accessor generators, such as Class::Accessor, to simple parameter validators, such as Params::Validate, to more comprehensive systems, such as Class::Contract and Class::Tangram. But, naturally, none of them could do exactly what I needed.</p>
<p>What I needed was an implementation of the &quot;Facade&quot; design pattern. Okay, this isn't a facade like the &quot;Gang of Four&quot; meant it, but it is in the respect that it creates classes with a common API so that objects of these classes can all be used identically, calling the same methods on each. This is done via the implementation of an introspection API. So the process of creating classes with Class::Meta not only creates attributes and accessors, but also creates objects that describe those classes. Using these descriptive objects, client applications can determine what to do with objects of Class::Meta-generated classes. This is particularly useful for user interface code.</p> <h2>TO DO</h2>
<ul> <li>Add support for an &quot;accessor&quot; parameter to add_attribute() that will be used for the accessor instead of generating one.</li> <li>Make class attribute accessors behave as they do in Class::Data::Inheritable.</li> <li>Modify class attribute accessors so that they are thread safe. This will involve sharing the attributes across threads, and locking them before changing their values. If they've also been made to behave as they do in Class::Data::Inheritable, we'll have to figure out a way to make it so that newly generated accessors for subclasses are shared between threads, too. This may not be easy.</li>
</ul> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/class-meta/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/class-meta/issues/&gt; or by sending mail to bug-Class-Meta@rt.cpan.org &lt;mailto:bug-Class-Meta@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>SEE ALSO</h2>
<p>First of all, use Class::Meta::Express instead of Class::Meta to declare your classes. I hope I've made that clear enough by now.</p>
<p>Other classes of interest within the Class::Meta distribution include:</p>
<dl> 
<dt>Class::Meta::Class</dt> 
 
<dt>Class::Meta::Constructor</dt> 
 
<dt>Class::Meta::Attribute</dt> 
 
<dt>Class::Meta::Method</dt> 
 
<dt>Class::Meta::Type</dt> 
 
<dt>Class::Meta::Types::Perl</dt> 
 
<dt>Class::Meta::Types::String</dt> 
 
<dt>Class::Meta::Types::Boolean</dt> 
 
<dt>Class::Meta::Types::Numeric</dt> 

</dl>
<p>For comparative purposes, you might also want to check out these fine modules:</p>
<dl> 
<dt>Class::Accessor</dt> 
<dd>Accessor and constructor automation.</dd> 
<dt>Params::Validate</dt> 
<dd>Parameter validation.</dd> 
<dt>Class::Contract</dt> 
<dd>Design by contract.</dd> 
<dt>Class::Tangram</dt> 
<dd>Accessor automation and data validation for Tangram applications.</dd> 
<dt>Class::Maker</dt> 
<dd>An ambitious yet under-documented module that also manages accessor and constructor generation, data validation, and provides a reflection API. It also supports serialization.</dd> 
<dt>Class::MOP</dt> 
<dd>Stevan Little's application of Perl 6 meta classes to Perl 5.</dd> 
<dt>Moose</dt> 
<dd>&quot;It's the new camel.&quot; Another extension of the Perl 5 object system, built on Class::MOP.</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "Moose::Manual::Attributes(3)"
name: "moose-manual-attributes"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-manual-attributes/"
description: "Moose::Manual::Attributes – Object attributes with Moose"
---

<p>Moose::Manual::Attributes – Object attributes with Moose</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>INTRODUCTION</h2>
<p>Moose attributes have many properties, and attributes are probably the single most powerful and flexible part of Moose. You can create a powerful class simply by declaring attributes. In fact, it's possible to have classes that consist solely of attribute declarations.</p>
<p>An attribute is a property that every member of a class has. For example, we might say that &quot;every &quot;Person&quot; object has a first name and last name&quot;. Attributes can be optional, so that we can say &quot;some &quot;Person&quot; objects have a social security number (and some don't)&quot;.</p>
<p>At its simplest, an attribute can be thought of as a named value (as in a hash) that can be read and set. However, attributes can also have defaults, type constraints, delegation and much more.</p>
<p>In other languages, attributes are also referred to as slots or properties.</p> <h2>ATTRIBUTE OPTIONS</h2>
<p>Use the &quot;has&quot; function to declare an attribute:</p>

<pre>  package Person;
  use Moose;
  has 'first_name' =&gt; ( is =&gt; 'rw' );
</pre>
<p>This says that all &quot;Person&quot; objects have an optional read-write &quot;first_name&quot; attribute.</p> <h3>Read-write vs. read-only</h3>
<p>The options passed to &quot;has&quot; define the properties of the attribute. There are many options, but in the simplest form you just need to set &quot;is&quot;, which can be either &quot;ro&quot; (read-only) or &quot;rw&quot; (read-write). When an attribute is &quot;rw&quot;, you can change it by passing a value to its accessor. When an attribute is &quot;ro&quot;, you may only read the current value of the attribute through its accessor. You can, however, set the attribute when creating the object by passing it to the constructor.</p>
<p>In fact, you could even omit &quot;is&quot;, but that gives you an attribute that has no accessor. This can be useful with other attribute options, such as &quot;handles&quot;. However, if your attribute generates <i>no</i> accessors, Moose will issue a warning, because that usually means the programmer forgot to say the attribute is read-only or read-write. If you really mean to have no accessors, you can silence this warning by setting &quot;is&quot; to &quot;bare&quot;.</p> <h3>Accessor methods</h3>
<p>Each attribute has one or more accessor methods. An accessor lets you read and write the value of that attribute for an object.</p>
<p>By default, the accessor method has the same name as the attribute. If you declared your attribute as &quot;ro&quot; then your accessor will be read-only. If you declared it as &quot;rw&quot;, you get a read-write accessor. Simple.</p>
<p>Given our &quot;Person&quot; example above, we now have a single &quot;first_name&quot; accessor that can read or write a &quot;Person&quot; object's &quot;first_name&quot; attribute's value.</p>
<p>If you want, you can also explicitly specify the method names to be used for reading and writing an attribute's value. This is particularly handy when you'd like an attribute to be publicly readable, but only privately settable. For example:</p>

<pre>  has 'weight' =&gt; (
      is     =&gt; 'ro',
      writer =&gt; '_set_weight',
  );
</pre>
<p>This might be useful if weight is calculated based on other methods. For example, every time the &quot;eat&quot; method is called, we might adjust weight. This lets us hide the implementation details of weight changes, but still provide the weight value to users of the class.</p>
<p>Some people might prefer to have distinct methods for reading and writing. In <i>Perl Best Practices</i>, Damian Conway recommends that reader methods start with &quot;get_&quot; and writer methods start with &quot;set_&quot;.</p>
<p>We can do exactly that by providing names for both the &quot;reader&quot; and &quot;writer&quot; methods:</p>

<pre>  has 'weight' =&gt; (
      is     =&gt; 'rw',
      reader =&gt; 'get_weight',
      writer =&gt; 'set_weight',
  );
</pre>
<p>If you're thinking that doing this over and over would be insanely tedious, you're right! Fortunately, Moose provides a powerful extension system that lets you override the default naming conventions. See Moose::Manual::MooseX for more details.</p> <h3>Predicate and clearer methods</h3>
<p>Moose allows you to explicitly distinguish between a false or undefined attribute value and an attribute which has not been set. If you want to access this information, you must define clearer and predicate methods for an attribute.</p>
<p>A predicate method tells you whether or not a given attribute is currently set. Note that an attribute can be explicitly set to &quot;undef&quot; or some other false value, but the predicate will return true.</p>
<p>The clearer method unsets the attribute. This is <i>not</i> the same as setting the value to &quot;undef&quot;, but you can only distinguish between them if you define a predicate method!</p>
<p>Here's some code to illustrate the relationship between an accessor, predicate, and clearer method.</p>

<pre>  package Person;
  use Moose;
  has 'ssn' =&gt; (
      is        =&gt; 'rw',
      clearer   =&gt; 'clear_ssn',
      predicate =&gt; 'has_ssn',
  );
  ...
  my $person = Person-&gt;new();
  $person-&gt;has_ssn; # false
  $person-&gt;ssn(undef);
  $person-&gt;ssn; # returns undef
  $person-&gt;has_ssn; # true
  $person-&gt;clear_ssn;
  $person-&gt;ssn; # returns undef
  $person-&gt;has_ssn; # false
  $person-&gt;ssn('123-45-6789');
  $person-&gt;ssn; # returns '123-45-6789'
  $person-&gt;has_ssn; # true
  my $person2 = Person-&gt;new( ssn =&gt; '111-22-3333');
  $person2-&gt;has_ssn; # true
</pre>
<p>By default, Moose does not make a predicate or clearer for you. You must explicitly provide names for them, and then Moose will create the methods for you.</p> <h3>Required or not?</h3>
<p>By default, all attributes are optional, and do not need to be provided at object construction time. If you want to make an attribute required, simply set the &quot;required&quot; option to true:</p>

<pre>  has 'name' =&gt; (
      is       =&gt; 'ro',
      required =&gt; 1,
  );
</pre>
<p>There are a couple caveats worth mentioning in regards to what &quot;required&quot; actually means.</p>
<p>Basically, all it says is that this attribute (&quot;name&quot;) must be provided to the constructor or it must have either a default or a builder. It does not say anything about its value, so it could be &quot;undef&quot;.</p>
<p>If you define a clearer method on a required attribute, the clearer <i>will</i> work, so even a required attribute can be unset after object construction.</p>
<p>This means that if you do make an attribute required, providing a clearer doesn't make much sense. In some cases, it might be handy to have a <i>private</i> &quot;clearer&quot; and &quot;predicate&quot; for a required attribute.</p> <h3>Default and builder methods</h3>
<p>Attributes can have default values, and Moose provides two ways to specify that default.</p>
<p>In the simplest form, you simply provide a non-reference scalar value for the &quot;default&quot; option:</p>

<pre>  has 'size' =&gt; (
      is        =&gt; 'ro',
      default   =&gt; 'medium',
      predicate =&gt; 'has_size',
  );
</pre>
<p>If the size attribute is not provided to the constructor, then it ends up being set to &quot;medium&quot;:</p>

<pre>  my $person = Person-&gt;new();
  $person-&gt;size; # medium
  $person-&gt;has_size; # true
</pre>
<p>You can also provide a subroutine reference for &quot;default&quot;. This reference will be called as a method on the object.</p>

<pre>  has 'size' =&gt; (
      is =&gt; 'ro',
      default =&gt;
          sub { ( 'small', 'medium', 'large' )[ int( rand 3 ) ] },
      predicate =&gt; 'has_size',
  );
</pre>
<p>This is a trivial example, but it illustrates the point that the subroutine will be called for every new object created.</p>
<p>When you provide a &quot;default&quot; subroutine reference, it is called as a method on the object, with no additional parameters:</p>

<pre>  has 'size' =&gt; (
      is      =&gt; 'ro',
      default =&gt; sub {
          my $self = shift;
          return $self-&gt;height &gt; 200 ? 'large' : 'average';
      },
  );
</pre>
<p>When the &quot;default&quot; is called during object construction, it may be called before other attributes have been set. If your default is dependent on other parts of the object's state, you can make the attribute &quot;lazy&quot;. Laziness is covered in the next section.</p>
<p>If you want to use a reference of any sort as the default value, you must return it from a subroutine.</p>

<pre>  has 'mapping' =&gt; (
      is      =&gt; 'ro',
      default =&gt; sub { {} },
  );
</pre>
<p>This is necessary because otherwise Perl would instantiate the reference exactly once, and it would be shared by all objects:</p>

<pre>  has 'mapping' =&gt; (
      is      =&gt; 'ro',
      default =&gt; {}, # wrong!
  );
</pre>
<p>Moose will throw an error if you pass a bare non-subroutine reference as the default.</p>
<p>If Moose allowed this then the default mapping attribute could easily end up shared across many objects. Instead, wrap it in a subroutine reference as we saw above.</p>
<p>This is a bit awkward, but it's just the way Perl works.</p>
<p>As an alternative to using a subroutine reference, you can supply a &quot;builder&quot; method for your attribute:</p>

<pre>  has 'size' =&gt; (
      is        =&gt; 'ro',
      builder   =&gt; '_build_size',
      predicate =&gt; 'has_size',
  );
  sub _build_size {
      return ( 'small', 'medium', 'large' )[ int( rand 3 ) ];
  }
</pre>
<p>This has several advantages. First, it moves a chunk of code to its own named method, which improves readability and code organization. Second, because this is a <i>named</i> method, it can be subclassed or provided by a role.</p>
<p>We strongly recommend that you use a &quot;builder&quot; instead of a &quot;default&quot; for anything beyond the most trivial default.</p>
<p>A &quot;builder&quot;, just like a &quot;default&quot;, is called as a method on the object with no additional parameters.</p>
<p><i>Builders allow subclassing</i></p>
<p>Because the &quot;builder&quot; is called <i>by name</i>, it goes through Perl's method resolution. This means that builder methods are both inheritable and overridable.</p>
<p>If we subclass our &quot;Person&quot; class, we can override &quot;_build_size&quot;:</p>

<pre>  package Lilliputian;
  use Moose;
  extends 'Person';
  sub _build_size { return 'small' }
</pre>
<p><i>Builders work well with roles</i></p>
<p>Because builders are called by name, they work well with roles. For example, a role could provide an attribute but require that the consuming class provide the &quot;builder&quot;:</p>

<pre>  package HasSize;
  use Moose::Role;
  requires '_build_size';
  has 'size' =&gt; (
      is      =&gt; 'ro',
      lazy    =&gt; 1,
      builder =&gt; '_build_size',
  );
  package Lilliputian;
  use Moose;
  with 'HasSize';
  sub _build_size { return 'small' }
</pre>
<p>Roles are covered in Moose::Manual::Roles.</p> <h3>Laziness</h3>
<p>Moose lets you defer attribute population by making an attribute &quot;lazy&quot;:</p>

<pre>  has 'size' =&gt; (
      is      =&gt; 'ro',
      lazy    =&gt; 1,
      builder =&gt; '_build_size',
  );
</pre>
<p>When &quot;lazy&quot; is true, the default is not generated until the reader method is called, rather than at object construction time. There are several reasons you might choose to do this.</p>
<p>First, if the default value for this attribute depends on some other attributes, then the attribute <i>must</i> be &quot;lazy&quot;. During object construction, defaults are not generated in a predictable order, so you cannot count on some other attribute being populated when generating a default.</p>
<p>Second, there's often no reason to calculate a default before it's needed. Making an attribute &quot;lazy&quot; lets you defer the cost until the attribute is needed. If the attribute is <i>never</i> needed, you save some CPU time.</p>
<p>We recommend that you make any attribute with a builder or non-trivial default &quot;lazy&quot; as a matter of course.</p>
<p><i>Lazy defaults and </i><i>$_</i></p>
<p>Please note that a lazy default or builder can be called anywhere, even inside a &quot;map&quot; or &quot;grep&quot;. This means that if your default sub or builder changes $_, something weird could happen. You can prevent this by adding local $_ inside your default or builder.</p> <h3>Constructor parameters (&quot;init_arg&quot;)</h3>
<p>By default, each attribute can be passed by name to the class's constructor. On occasion, you may want to use a different name for the constructor parameter. You may also want to make an attribute unsettable via the constructor.</p>
<p>You can do either of these things with the &quot;init_arg&quot; option:</p>

<pre>  has 'bigness' =&gt; (
      is       =&gt; 'ro',
      init_arg =&gt; 'size',
  );
</pre>
<p>Now we have an attribute named &quot;bigness&quot;, but we pass &quot;size&quot; to the constructor.</p>
<p>Even more useful is the ability to disable setting an attribute via the constructor. This is particularly handy for private attributes:</p>

<pre>  has '_genetic_code' =&gt; (
      is       =&gt; 'ro',
      lazy     =&gt; 1,
      builder  =&gt; '_build_genetic_code',
      init_arg =&gt; undef,
  );
</pre>
<p>By setting the &quot;init_arg&quot; to &quot;undef&quot;, we make it impossible to set this attribute when creating a new object.</p> <h3>Weak references</h3>
<p>Moose has built-in support for weak references. If you set the &quot;weak_ref&quot; option to a true value, then it will call &quot;Scalar::Util::weaken&quot; whenever the attribute is set:</p>

<pre>  has 'parent' =&gt; (
      is       =&gt; 'rw',
      weak_ref =&gt; 1,
  );
  $node-&gt;parent($parent_node);
</pre>
<p>This is very useful when you're building objects that may contain circular references.</p>
<p>When the object in a weak reference goes out of scope, the attribute's value will become &quot;undef&quot; &quot;behind the scenes&quot;. This is done by the Perl interpreter directly, so Moose does not see this change. This means that triggers don't fire, coercions aren't applied, etc.</p>
<p>The attribute is not cleared, so a predicate method for that attribute will still return true. Similarly, when the attribute is next accessed, a default value will not be generated.</p> <h3>Triggers</h3>
<p>A &quot;trigger&quot; is a subroutine that is called whenever the attribute is set:</p>

<pre>  has 'size' =&gt; (
      is      =&gt; 'rw',
      trigger =&gt; \&amp;_size_set,
  );
  sub _size_set {
      my ( $self, $size, $old_size ) = @_;
      my $msg = $self-&gt;name;
      if ( @_ &gt; 2 ) {
          $msg .= &quot; - old size was $old_size&quot;;
      }
      $msg .= &quot; - size is now $size&quot;;
      warn $msg;
  }
</pre>
<p>The trigger is called <i>after</i> an attribute's value is set. It is called as a method on the object, and receives the new and old values as its arguments. If the attribute had not previously been set at all, then only the new value is passed. This lets you distinguish between the case where the attribute had no value versus when the old value was &quot;undef&quot;.</p>
<p>This differs from an &quot;after&quot; method modifier in two ways. First, a trigger is only called when the attribute is set, as opposed to whenever the accessor method is called (for reading or writing). Second, it is also called when an attribute's value is passed to the constructor.</p>
<p>However, triggers are <i>not</i> called when an attribute is populated from a &quot;default&quot; or &quot;builder&quot;.</p> <h3>Attribute types</h3>
<p>Attributes can be restricted to only accept certain types:</p>

<pre>  has 'first_name' =&gt; (
      is  =&gt; 'ro',
      isa =&gt; 'Str',
  );
</pre>
<p>This says that the &quot;first_name&quot; attribute must be a string.</p>
<p>Moose also provides a shortcut for specifying that an attribute only accepts objects that do a certain role:</p>

<pre>  has 'weapon' =&gt; (
      is   =&gt; 'rw',
      does =&gt; 'MyApp::Weapon',
  );
</pre>
<p>See the Moose::Manual::Types documentation for a complete discussion of Moose's type system.</p> <h3>Delegation</h3>
<p>An attribute can define methods which simply delegate to its value:</p>

<pre>  has 'hair_color' =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; 'Graphics::Color::RGB',
      handles =&gt; { hair_color_hex =&gt; 'as_hex_string' },
  );
</pre>
<p>This adds a new method, &quot;hair_color_hex&quot;. When someone calls &quot;hair_color_hex&quot;, internally, the object just calls &quot;$self-&gt;hair_color-&gt;as_hex_string&quot;.</p>
<p>See Moose::Manual::Delegation for documentation on how to set up delegation methods.</p> <h3>Attribute traits and metaclasses</h3>
<p>One of Moose's best features is that it can be extended in all sorts of ways through the use of metaclass traits and custom metaclasses.</p>
<p>You can apply one or more traits to an attribute:</p>

<pre>  use MooseX::MetaDescription;
  has 'size' =&gt; (
      is          =&gt; 'ro',
      traits      =&gt; ['MooseX::MetaDescription::Meta::Trait'],
      description =&gt; {
          html_widget  =&gt; 'text_input',
          serialize_as =&gt; 'element',
      },
  );
</pre>
<p>The advantage of traits is that you can mix more than one of them together easily (in fact, a trait is just a role under the hood).</p>
<p>There are a number of MooseX modules on CPAN which provide useful attribute metaclasses and traits. See Moose::Manual::MooseX for some examples. You can also write your own metaclasses and traits. See the &quot;Meta&quot; and &quot;Extending&quot; recipes in Moose::Cookbook for examples.</p> <h3>Native Delegations</h3>
<p>Native delegations allow you to delegate to standard Perl data structures as if they were objects.</p>
<p>For example, we can pretend that an array reference has methods like push(), shift(), map(), count(), and more.</p>

<pre>  has 'options' =&gt; (
      traits  =&gt; ['Array'],
      is      =&gt; 'ro',
      isa     =&gt; 'ArrayRef[Str]',
      default =&gt; sub { [] },
      handles =&gt; {
          all_options    =&gt; 'elements',
          add_option     =&gt; 'push',
          map_options    =&gt; 'map',
          option_count   =&gt; 'count',
          sorted_options =&gt; 'sort',
      },
  );
</pre>
<p>See Moose::Manual::Delegation for more details.</p> <h2>ATTRIBUTE INHERITANCE</h2>
<p>By default, a child inherits all of its parent class(es)' attributes as-is. However, you can change most aspects of the inherited attribute in the child class. You cannot change any of its associated method names (reader, writer, predicate, etc).</p>
<p>To change some aspects of an attribute, you simply prepend a plus sign (&quot;+&quot;) to its name:</p>

<pre>  package LazyPerson;
  use Moose;
  extends 'Person';
  has '+first_name' =&gt; (
      lazy    =&gt; 1,
      default =&gt; 'Bill',
  );
</pre>
<p>Now the &quot;first_name&quot; attribute in &quot;LazyPerson&quot; is lazy, and defaults to 'Bill'.</p>
<p>We recommend that you exercise caution when changing the type (&quot;isa&quot;) of an inherited attribute.</p> <h3>Attribute Inheritance and Method Modifiers</h3>
<p>When an inherited attribute is defined, that creates an entirely new set of accessors for the attribute (reader, writer, predicate, etc.). This is necessary because these may be what was changed when inheriting the attribute.</p>
<p>As a consequence, any method modifiers defined on the attribute's accessors in an ancestor class will effectively be ignored, because the new accessors live in the child class and do not see the modifiers from the parent class.</p> <h2>MULTIPLE ATTRIBUTE SHORTCUTS</h2>
<p>If you have a number of attributes that differ only by name, you can declare them all at once:</p>

<pre>  package Point;
  use Moose;
  has [ 'x', 'y' ] =&gt; ( is =&gt; 'ro', isa =&gt; 'Int' );
</pre>
<p>Also, because &quot;has&quot; is just a function call, you can call it in a loop:</p>

<pre>  for my $name ( qw( x y ) ) {
      my $builder = '_build_' . $name;
      has $name =&gt; ( is =&gt; 'ro', isa =&gt; 'Int', builder =&gt; $builder );
  }
</pre> <h2>MORE ON ATTRIBUTES</h2>
<p>Moose attributes are a big topic, and this document glosses over a few aspects. We recommend that you read the Moose::Manual::Delegation and Moose::Manual::Types documents to get a more complete understanding of attribute features.</p> <h2>A FEW MORE OPTIONS</h2>
<p>Moose has lots of attribute options. The ones listed below are superseded by some more modern features, but are covered for the sake of completeness.</p> <h3>The &quot;documentation&quot; option</h3>
<p>You can provide a piece of documentation as a string for an attribute:</p>

<pre>  has 'first_name' =&gt; (
      is            =&gt; 'rw',
      documentation =&gt; q{The person's first (personal) name},
  );
</pre>
<p>Moose does absolutely nothing with this information other than store it.</p> <h3>The &quot;auto_deref&quot; option</h3>
<p>If your attribute is an array reference or hash reference, the &quot;auto_deref&quot; option will make Moose dereference the value when it is returned from the reader method <i>in list context</i>:</p>

<pre>  my %map = $object-&gt;mapping;
</pre>
<p>This option only works if your attribute is explicitly typed as an &quot;ArrayRef&quot; or &quot;HashRef&quot;. When the reader is called in <i>scalar</i> context, the reference itself is returned.</p>
<p>However, we recommend that you use Moose::Meta::Attribute::Native traits for these types of attributes, which gives you much more control over how they are accessed and manipulated. See also &quot;Use Moose::Meta::Attribute::Native traits instead of auto deref&quot; in Moose::Manual::BestPractices.</p> <h3>Initializer</h3>
<p>Moose provides an attribute option called &quot;initializer&quot;. This is called when the attribute's value is being set in the constructor, and lets you change the value before it is set.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

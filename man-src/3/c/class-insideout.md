---
title: "Class::InsideOut(3)"
name: "class-insideout"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-insideout/"
description: "Class::InsideOut – a safe, simple inside-out object construction kit"
---

<p>Class::InsideOut – a safe, simple inside-out object construction kit</p> <h2>VERSION</h2>
<p>version 1.14</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Class;
 
  use Class::InsideOut qw( public readonly private register id );
 
  public     name =&gt; my %name;    # accessor: name()
  readonly   ssn  =&gt; my %ssn;     # read-only accessor: ssn()
  private    age  =&gt; my %age;     # no accessor
 
  sub new { register( shift ) }
 
  sub greeting {
    my $self = shift;
    return "Hello, my name is $name{ id $self }";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple, safe and streamlined toolkit for building inside-out objects. Unlike most other inside-out object building modules already on CPAN, this module aims for minimalism and robustness:</p>
<ul> <li>Does not require derived classes to subclass it</li> <li>Uses no source filters, attributes or &quot;CHECK&quot; blocks</li> <li>Supports any underlying object type including black-box inheritance</li> <li>Does not leak memory on object destruction</li> <li>Overloading-safe</li> <li>Thread-safe for Perl 5.8.5 or better</li> <li>&quot;mod_perl&quot; compatible</li> <li>Makes no assumption about inheritance or initializer needs</li>
</ul>
<p>It provides the minimal support necessary for creating safe inside-out objects and generating flexible accessors.</p> <h3>Additional documentation</h3>
<ul> <li>Class::InsideOut::Manual::About -- Guide to the inside-out technique, the &quot;Class::InsideOut&quot; philosophy, and other inside-out implementations</li> <li>Class::InsideOut::Manual::Advanced -- Advanced topics including customizing accessors, black-box inheritance, serialization and thread safety</li>
</ul> <h2>USAGE</h2> <h3>Importing &quot;Class::InsideOut&quot;</h3>
<p>&quot;Class::InsideOut&quot; automatically imports several critical methods into the calling package, including &quot;DESTROY&quot; and support methods for serializing objects with &quot;Storable&quot;. These methods are intimately tied to correct functioning of inside-out objects and will always be imported regardless of whether additional functions are requested.</p>
<p>Additional functions may be imported as usual by including them as arguments to &quot;use&quot;. For example:</p>

<pre>  use Class::InsideOut qw( register public );
 
  public name =&gt; my %name;
 
  sub new { register( shift ) }
</pre>
<p>As a shortcut, &quot;Class::InsideOut&quot; supports two tags for importing sets of functions:</p>
<ul> <li>&quot;:std&quot; provides &quot;id&quot;, &quot;private&quot;, &quot;public&quot;, &quot;readonly&quot; and &quot;register&quot;</li> <li>&quot;:all&quot; imports all functions (including an optional constructor)</li>
</ul>
<p><b>Note</b>: Automatic imports can be bypassed via &quot;require&quot; or by passing an empty list to &quot;use Class::InsideOut&quot;. There is almost no circumstance in which this is a good idea.</p> <h3>Object properties and accessors</h3>
<p>Object properties are declared with the &quot;public&quot;, &quot;readonly&quot; and &quot;private&quot; functions. They must be passed a label and the lexical hash that will be used to store object properties:</p>

<pre>  public   name =&gt; my %name;
  readonly ssn  =&gt; my %ssn;
  private  age  =&gt; my %age;
</pre>
<p>Properties for an object are accessed through an index into the lexical hash based on the memory address of the object. This memory address <i>must</i> be obtained via &quot;Scalar::Util::refaddr&quot;. The alias &quot;id&quot; may be imported for brevity.</p>

<pre>  $name{ refaddr $self } = &quot;James&quot;;
  $ssn { id      $self } = 123456789;
  $age { id      $self } = 32;
</pre>
<p><b>Tip</b>: since &quot;refaddr&quot; and &quot;id&quot; are function calls, it may be efficient to store the value once at the beginning of a method, particularly if it is being called repeatedly, e.g. within a loop.</p>
<p>Object properties declared with &quot;public&quot; will have an accessor created with the same name as the label. If the accessor is passed an argument, the property will be set to the argument. The accessor always returns the value of the property.</p>

<pre>  # Outside the class
  $person = My::Class-&gt;new;
  $person-&gt;name( &quot;Larry&quot; );
</pre>
<p>Object properties declared with &quot;readonly&quot; will have a read-only accessor created. The accessor will die if passed an argument to set the property value. The property may be set directly in the hash from within the class package as usual.</p>

<pre>  # Inside the class
  $ssn { id $person } = 987654321;
 
  # Inside or outside the class
  $person-&gt;ssn( 123456789 );      # dies
</pre>
<p>Property accessors may also be hand-written by declaring the property &quot;private&quot; and writing whatever style of accessor is desired. For example:</p>

<pre>  sub age     { $age{ id $_[0] } }
  sub set_age { $age{ id $_[0] } = $_[1] }
</pre>
<p>Hand-written accessors will be very slightly faster as generated accessors hold a reference to the property hash rather than accessing the property hash directly.</p>
<p>It is also possible to use a package hash instead of a lexical hash to store object properties:</p>

<pre>  public name =&gt; our %name;
</pre>
<p>However, this makes private object data accessible outside the class and incurs a slight performance penalty when accessing the property hash directly; it is not recommended to do this unless you really need it for some specialized reason.</p> <h3>Object construction</h3>
<p>&quot;Class::InsideOut&quot; provides no default constructor method as there are many possible ways of constructing an inside-out object. This avoids constraining users to any particular object initialization or superclass initialization methodology.</p>
<p>By using the memory address of the object as the index for properties, <i>any</i> type of reference may be used as the basis for an inside-out object with &quot;Class::InsideOut&quot;.</p>

<pre>  sub new {
    my $class = shift;
 
    my $self = \( my $scalar );    # anonymous scalar
  # my $self = {};                 # anonymous hash
  # my $self = [];                 # anonymous array
  # open my $self, &quot;&lt;&quot;, $filename; # filehandle reference
 
    bless $self, $class;
    register( $self );
  }
</pre>
<p>However, to ensure that the inside-out object is thread-safe, the &quot;register&quot; function <i>must</i> be called on the newly created object. The &quot;register&quot; function may also be called with just the class name for the common case of blessing an anonymous scalar.</p>

<pre>  register( $class ); # same as register( bless \(my $s), $class )
</pre>
<p>As a convenience, &quot;Class::InsideOut&quot; provides an optional &quot;new&quot; constructor for simple objects. This constructor automatically initializes the object from key/value pairs passed to the constructor for all keys matching the name of a property (including otherwise &quot;private&quot; or &quot;readonly&quot; properties).</p>
<p>A more advanced technique for object construction uses another object, usually a superclass object, as the object reference. See &quot;black-box inheritance&quot; in Class::InsideOut::Manual::Advanced.</p> <h3>Object destruction</h3>
<p>&quot;Class::InsideOut&quot; automatically exports a special &quot;DESTROY&quot; function. This function cleans up object property memory for all declared properties the class and for all &quot;Class::InsideOut&quot; based classes in the @ISA array to avoid memory leaks or data collision.</p>
<p>Additionally, if a user-supplied &quot;DEMOLISH&quot; function is available in the same package, it will be called with the object being destroyed as its argument. &quot;DEMOLISH&quot; can be used for custom destruction behavior such as updating class properties, closing sockets or closing database connections. Object properties will not be deleted until after &quot;DEMOLISH&quot; returns.</p>

<pre>  # Sample DEMOLISH: Count objects demolished (for whatever reason)
 
  my $objects_destroyed;
 
  sub DEMOLISH {
    $objects_destroyed++;
  }
</pre>
<p>&quot;DEMOLISH&quot; will only be called if it exists for an object's actual class. &quot;DEMOLISH&quot; will not be inherited and &quot;DEMOLISH&quot; will not be called automatically for any superclasses.</p>
<p>&quot;DEMOLISH&quot; should manage any necessary calls to superclass &quot;DEMOLISH&quot; methods. As with &quot;new&quot;, implementation details are left to the user based on the user's approach to object inheritance. Depending on how the inheritance chain is constructed and how &quot;DEMOLISH&quot; is being used, users may wish to entirely override superclass &quot;DEMOLISH&quot; methods, rely upon &quot;SUPER::DEMOLISH&quot;, or may prefer to walk the entire @ISA tree:</p>

<pre>  use Class::ISA;
 
  sub DEMOLISH {
    my $self = shift;
    # class specific demolish actions
 
    # DEMOLISH for all parent classes, but only once
    my @parents = Class::ISA::super_path( __PACKAGE__ );
    my %called;
    for my $p ( @parents  ) {
      my $demolish = $p-&gt;can('DEMOLISH');
      $demolish-&gt;($self) if not $called{ $demolish }++;
    }
  }
</pre> <h2>FUNCTIONS</h2> <h3>&quot;id&quot;</h3>
<pre>  $name{ id $object } = &quot;Larry&quot;;
</pre>
<p>This is a shorter, mnemonic alias for &quot;Scalar::Util::refaddr&quot;. It returns the memory address of an object (just like &quot;refaddr&quot;) as the index to access the properties of an inside-out object.</p> <h3>&quot;new&quot;</h3>
<pre>  My::Class-&gt;new( name =&gt; &quot;Larry&quot;, age =&gt; 42 );
</pre>
<p>This simplistic constructor is provided as a convenience and is only exported on request. When called as a class method, it returns a blessed anonymous scalar. Arguments will be used to initialize all matching inside-out class properties in the @ISA tree. The argument may be a hash or hash reference.</p>
<p>Note: Properties are set directly, not via accessors. This means &quot;set_hook&quot; functions will not be called. For more robust argument checking, you will need to implement your own constructor.</p> <h3>&quot;options&quot;</h3>
<pre>  Class::InsideOut::options( \%new_options );
  %current_options = Class::InsideOut::options();
</pre>
<p>The &quot;options&quot; function sets default options for use with all subsequent property definitions for the calling package. If called without arguments, this function will return the options currently in effect. When called with a hash reference of options, these will be joined with the existing defaults, overriding any options of the same name.</p> <h3>&quot;private&quot;</h3>
<pre>  private weight =&gt; my %weight;
  private haircolor =&gt; my %hair_color, { %options };
</pre>
<p>This is an alias to &quot;property&quot; that also sets the privacy option to 'private'. It will override default options or options passed as an argument.</p> <h3>&quot;property&quot;</h3>
<pre>  property name =&gt; my %name;
  property rank =&gt; my %rank, { %options };
</pre>
<p>Declares an inside-out property. Two arguments are required and a third is optional. The first is a label for the property; this label will be used for introspection and generating accessors and thus must be a valid perl identifier. The second argument must be the lexical hash that will be used to store data for that property. Note that the &quot;my&quot; keyword can be included as part of the argument rather than as a separate statement. The property will be tracked for memory cleanup during object destruction and for proper thread-safety.</p>
<p>If a third, optional argument is provided, it must be a reference to a hash of options that will be applied to the property and will override any default options that have been set.</p> <h3>&quot;public&quot;</h3>
<pre>  public height =&gt; my %height;
  public age =&gt; my %age, { %options };
</pre>
<p>This is an alias to &quot;property&quot; that also sets the privacy option to 'public'. It will override default options or options passed as an argument.</p> <h3>&quot;readonly&quot;</h3>
<pre>  readonly ssn =&gt; my %ssn;
  readonly fingerprint =&gt; my %fingerprint, { %options };
</pre>
<p>This is an alias to &quot;property&quot; that sets the privacy option to 'public' and adds a &quot;set_hook&quot; option that dies if an attempt is made to use the accessor to change the property. It will override default options or options passed as an argument.</p> <h3>&quot;register&quot;</h3>
<pre>  register( bless( $object, $class ) ); # register the object 
  register( $reference, $class );       # automatic bless 
  register( $class );                   # automatic blessed scalar
</pre>
<p>Registers objects for thread-safety. This should be called as part of a constructor on a object blessed into the current package. Returns the resulting object. When called with only a class name, &quot;register&quot; will bless an anonymous scalar reference into the given class. When called with both a reference and a class name, &quot;register&quot; will bless the reference into the class.</p> <h2>OPTIONS</h2>
<p>Options customize how properties are generated. Options may be set as a default with the &quot;options&quot; function or passed as a hash reference to &quot;public&quot;, &quot;private&quot; or &quot;property&quot;.</p>
<p>Valid options include:</p> <h3>&quot;privacy&quot;</h3>
<pre>  property rank =&gt; my %rank, { privacy =&gt; 'public' };
  property serial =&gt; my %serial, { privacy =&gt; 'private' };
</pre>
<p>If the <i>privacy</i> option is set to <i>public</i>, an accessor will be created with the same name as the label. If the accessor is passed an argument, the property will be set to the argument. The accessor always returns the value of the property.</p> <h3>&quot;get_hook&quot;</h3>
<pre>  public list =&gt; my %list, {
      get_hook =&gt; sub { @$_ }
  };
</pre>
<p>Defines an accessor hook for when values are retrieved. $_ is locally aliased to the property value for the object. <i>The return value of the hook is</i> <i>passed through as the return value of the accessor.</i> See &quot;Customizing Accessors&quot; in Class::InsideOut::Manual::Advanced for details.</p>
<p>The hook must be a coderef, including blessed coderefs and overloaded objects.</p> <h3>&quot;set_hook&quot;</h3>
<pre>  public age =&gt; my %age, {
     set_hook =&gt; sub { /^\d+$/ or die &quot;must be an integer&quot; }
  };
</pre>
<p>Defines an accessor hook for when values are set. The hook subroutine receives the entire argument list. $_ is locally aliased to the first argument for convenience. The property receives the value of $_. See &quot;Customizing Accessors&quot; in Class::InsideOut::Manual::Advanced for details.</p>
<p>The hook must be a coderef, including blessed coderefs and overloaded objects.</p> <h2>SEE ALSO</h2>
<p>Programmers seeking a more full-featured approach to inside-out objects are encouraged to explore Object::InsideOut. Other implementations are also noted in Class::InsideOut::Manual::About.</p> <h2>KNOWN LIMITATIONS</h2>
<p>Requires weak reference support (Perl &gt;= 5.6) and <b>Scalar::Util::weaken()</b> to avoid memory leaks and to provide thread-safety.</p> <h2>ROADMAP</h2>
<p>Features slated for after the 1.0 release include:</p>
<ul> <li>Adding support for Data::Dump::Streamer serialization hooks</li> <li>Adding additional accessor styles (e.g. <b>get_name()</b>/<b>set_name()</b>)</li> <li>Further documentation revisions and clarification</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/class-insideout/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/class-insideout&gt;</p>

<pre>  git clone https://github.com/dagolden/class-insideout.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Toby Inkster &lt;tonyink@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2006 by David A. Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

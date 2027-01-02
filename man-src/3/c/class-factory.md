---
title: "Class::Factory(3)"
name: "class-factory"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-factory/"
description: "Class::Factory – Base class for dynamic factory classes"
---

<p>Class::Factory – Base class for dynamic factory classes</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Factory;
  use base qw( Class::Factory );
 
  # Add our default types
 
  # This type is loaded when the statement is run
 
  __PACKAGE__-&gt;add_factory_type( perl =&gt; 'My::Factory::Perl' );
  # This type is loaded on the first request for type 'blech'
 
  __PACKAGE__-&gt;register_factory_type( blech =&gt; 'My::Factory::Blech' );
 
  1;
  # Adding a new factory type in code -- 'Other::Custom::Class' is
  # brought in via 'require' immediately
 
  My::Factory-&gt;add_factory_type( custom =&gt; 'Other::Custom::Class' );
  my $custom_object = My::Factory-&gt;new( 'custom', { this =&gt; 'that' } );
 
  # Registering a new factory type in code; 'Other::Custom::ClassTwo'
  # isn't brought in yet...
 
  My::Factory-&gt;register_factory_type( custom_two =&gt; 'Other::Custom::ClassTwo' );
 
  # ...it's only 'require'd when the first instance of the type is
  # created
 
  my $custom_object = My::Factory-&gt;new( 'custom_two', { this =&gt; 'that' } );
  # Get all the loaded and registered classes and types
 
  my @loaded_classes     = My::Factory-&gt;get_loaded_classes;
  my @loaded_types       = My::Factory-&gt;get_loaded_types;
  my @registered_classes = My::Factory-&gt;get_registered_classes;
  my @registered_types   = My::Factory-&gt;get_registered_types;
  # Get a registered class by it's factory type
  
  my $registered_class = My::Factory-&gt;get_registered_class( 'type' );
  # Ask the object created by the factory: Where did I come from?
 
  my $custom_object = My::Factory-&gt;new( 'custom' );
  print "Object was created by factory: ",
       $custom_object-&gt;get_my_factory, " ",
       "and is of type: ",
       $custom_object-&gt;get_my_factory_type;
  # Remove a factory type
  My::Factory-&gt;remove_factory_type('perl');
  # Unregister a factory type
  My::Factory-&gt;unregister_factory_type('blech');</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple module that factory classes can use to generate new types of objects on the fly, providing a consistent interface to common groups of objects.</p>
<p>Factory classes are used when you have different implementations for the same set of tasks but may not know in advance what implementations you will be using. Configuration files are a good example of this. There are four basic operations you would want to do with any configuration: read the file in, lookup a value, set a value, write the file out. There are also many different types of configuration files, and you may want users to be able to provide an implementation for their own home-grown configuration format.</p>
<p>With a factory class this is easy. To create the factory class, just subclass &quot;Class::Factory&quot; and create an interface for your configuration serializer. &quot;Class::Factory&quot; even provides a simple constructor for you. Here's a sample interface and our two built-in configuration types:</p>

<pre> package My::ConfigFactory;
 
 use strict;
 use base qw( Class::Factory );
 
 sub read  { die &quot;Define read() in implementation&quot; }
 sub write { die &quot;Define write() in implementation&quot; }
 sub get   { die &quot;Define get() in implementation&quot; }
 sub set   { die &quot;Define set() in implementation&quot; }
 
 __PACKAGE__-&gt;add_factory_type( ini  =&gt; 'My::IniReader' );
 __PACKAGE__-&gt;add_factory_type( perl =&gt; 'My::PerlReader' );
 
 1;
</pre>
<p>And then users can add their own subclasses:</p>

<pre> package My::CustomConfig;
 
 use strict;
 use base qw( My::ConfigFactory );
 
 sub init {
     my ( $self, $filename, $params ) = @_;
     if ( $params-&gt;{base_url} ) {
         $self-&gt;read_from_web( join( '/', $params-&gt;{base_url}, $filename ) );
     }
     else {
         $self-&gt;read( $filename );
     }
     return $self;
 }
 
 sub read  { ... implementation to read a file ... }
 sub write { ... implementation to write a file ...  }
 sub get   { ... implementation to get a value ... }
 sub set   { ... implementation to set a value ... }
 
 sub read_from_web { ... implementation to read via http ... }
 
 # Now register my type with the factory
 
 My::ConfigFactory-&gt;add_factory_type( 'mytype' =&gt; __PACKAGE__ );
 
 1;
</pre>
<p>(You may not wish to make your factory the same as your interface, but this is an abbreviated example.)</p>
<p>So now users can use the custom configuration with something like:</p>

<pre> #!/usr/bin/perl
 
 use strict;
 use My::ConfigFactory;
 use My::CustomConfig;   # this adds the factory type 'custom'...
 
 my $config = My::ConfigFactory-&gt;new( 'custom', 'myconf.dat' );
 print &quot;Configuration is a: &quot;, ref( $config ), &quot;\n&quot;;
</pre>
<p>Which prints:</p>

<pre> Configuration is a My::CustomConfig
</pre>
<p>And they can even add their own:</p>

<pre> My::ConfigFactory-&gt;register_factory_type( 'newtype' =&gt; 'My::New::ConfigReader' );
</pre>
<p>This might not seem like a very big win, and for small standalone applications probably isn't. But when you develop large applications the &quot;(add|register)_factory_type()&quot; step will almost certainly be done at application initialization time, hidden away from the eyes of the application developer. That developer will only know that she can access the different object types as if they are part of the system.</p>
<p>As you see in the example above implementation for subclasses is very simple -- just add &quot;Class::Factory&quot; to your inheritance tree and you are done.</p> <h3>Gotchas</h3>
<p>All type-to-class mapping information is stored under the original subclass name. So the following will not do what you expect:</p>

<pre> package My::Factory;
 use base qw( Class::Factory );
 ...
 package My::Implementation;
 use base qw( My::Factory );
 ...
 My::Implementation-&gt;register_factory_type( impl =&gt; 'My::Implementation' );
</pre>
<p>This does not register 'My::Implementation' under 'My::Factory' as you would like, it registers the type under 'My::Implementation' because that's the class we used to invoke the 'register_factory_type' method. Make all &quot;add_factory_type()&quot; and &quot;register_factory_type()&quot; invocations with the original factory class name and you'll be golden.</p> <h3>Registering Factory Types</h3>
<p>As an additional feature, you can have your class accept registered types that get brought in only when requested. This lazy loading feature can be very useful when your factory offers many choices and users will only need one or two of them at a time, or when some classes the factory generates use libraries that some users may not have installed.</p>
<p>For example, say I have a factory that generates an object which parses GET/POST parameters. One type uses the ubiquitous CGI module, the other uses the faster but rarer Apache::Request. Many systems do not have Apache::Request installed so we do not want to 'use' the module whenever we create the factory.</p>
<p>Instead, we will register these types with the factory and only when that type is requested will we bring that implementation in. To extend our configuration example above we'll change the configuration factory to use &quot;register_factory_type()&quot; instead of &quot;add_factory_type()&quot;:</p>

<pre> package My::ConfigFactory;
 
 use strict;
 use base qw( Class::Factory );
 
 sub read  { die &quot;Define read() in implementation&quot; }
 sub write { die &quot;Define write() in implementation&quot; }
 sub get   { die &quot;Define get() in implementation&quot; }
 sub set   { die &quot;Define set() in implementation&quot; }
 
 __PACKAGE__-&gt;register_factory_type( ini  =&gt; 'My::IniReader' );
 __PACKAGE__-&gt;register_factory_type( perl =&gt; 'My::PerlReader' );
 
 1;
</pre>
<p>This way you can leave the actual inclusion of the module for people who would actually use it. For our configuration example we might have:</p>

<pre> My::ConfigFactory-&gt;register_factory_type( SOAP =&gt; 'My::Config::SOAP' );
</pre>
<p>So the &quot;My::Config::SOAP&quot; class will only get included at the first request for a configuration object of that type:</p>

<pre> my $config = My::ConfigFactory-&gt;new( 'SOAP', 'http://myco.com/',
                                              { port =&gt; 8080, ... } );
</pre> <h3>Subclassing</h3>
<p>Piece of cake:</p>

<pre> package My::Factory;
 use base qw( Class::Factory );
</pre>
<p>or the old-school:</p>

<pre> package My::Factory;
 use Class::Factory;
 @My::Factory::ISA = qw( Class::Factory );
</pre>
<p>You can also override two methods for logging/error handling. There are a few instances where &quot;Class::Factory&quot; may generate a warning message, or even a fatal error. Internally, these are handled using &quot;warn&quot; and &quot;die&quot;, respectively.</p>
<p>This may not always be what you want though. Maybe you have a different logging facility you wish to use. Perhaps you have a more sophisticated method of handling errors (like Log::Log4perl. If this is the case, you are welcome to override either of these methods.</p>
<p>Currently, these two methods are implemented like the following:</p>

<pre> sub factory_log   { shift; warn @_, &quot;\n&quot; }
 sub factory_error { shift; die @_, &quot;\n&quot; }
</pre>
<p>Assume that instead of using &quot;warn&quot;, you wish to use Log::Log4perl. So, in your subclass, you might override &quot;factory_log&quot; like so:</p>

<pre> sub factory_log {
     shift;
     my $logger = get_logger;
     $logger-&gt;warn( @_ );
 }
</pre> <h3>Common Usage Pattern: Initializing from the constructor</h3>
<p>This is a very common pattern: Subclasses create an &quot;init()&quot; method that gets called when the object is created:</p>

<pre> package My::Factory;
 
 use strict;
 use base qw( Class::Factory );
 
 1;
</pre>
<p>And here is what a subclass might look like -- note that it doesn't have to subclass &quot;My::Factory&quot; as our earlier examples did:</p>

<pre> package My::Subclass;
 
 use strict;
 use base qw( Class::Accessor );
 
 my @CONFIG_FIELDS = qw( status created_on created_by updated_on updated_by );
 my @FIELDS = ( 'filename', @CONFIG_FIELDS );
 My::Subclass-&gt;mk_accessors( @FIELDS );
 
 # Note: we have taken the flattened C&lt;@params&gt; passed in and assigned
 # the first element as C&lt;$filename&gt; and the other element as a
 # hashref C&lt;$params&gt;
 sub init {
     my ( $self, $filename, $params ) = @_;
     unless ( -f $filename ) {
         die &quot;Filename [$filename] does not exist. Object cannot be created&quot;;
     }
     $self-&gt;filename( filename );
     $self-&gt;read_file_contents;
     foreach my $field ( @CONFIG_FIELDS ) {
         $self-&gt;{ $field } = $params-&gt;{ $field } if ( $params-&gt;{ $field } );
     }
     return $self;
 }
</pre>
<p>The parent class (&quot;My::Factory&quot;) has made as part of its definition that the only parameters to be passed to the &quot;init()&quot; method are $filename and $params, in that order. It could just as easily have specified a single hashref parameter.</p>
<p>These sorts of specifications are informal and not enforced by this &quot;Class::Factory&quot;.</p> <h3>Registering Common Types by Default</h3>
<p>Many times you will want the parent class to automatically register the types it knows about:</p>

<pre> package My::Factory;
 
 use strict;
 use base qw( Class::Factory );
 
 My::Factory-&gt;register_factory_type( type1 =&gt; 'My::Impl::Type1' );
 My::Factory-&gt;register_factory_type( type2 =&gt; 'My::Impl::Type2' );
 
 1;
</pre>
<p>This allows the default types to be registered when the factory is initialized. So you can use the default implementations without any more registering/adding:</p>

<pre> #!/usr/bin/perl
 use strict;
 use My::Factory;
 
 my $impl1 = My::Factory-&gt;new( 'type1' );
 my $impl2 = My::Factory-&gt;new( 'type2' );
</pre> <h2>METHODS</h2> <h3>Factory Methods</h3>
<p><b>new( </b><b>$type</b><b>, </b><b>@params</b><b> )</b></p>
<p>This is a default constructor you can use. It is quite simple:</p>

<pre> sub new {
     my ( $pkg, $type, @params ) = @_;
     my $class = $pkg-&gt;get_factory_class( $type );
     return undef unless ( $class );
     my $self = bless( {}, $class );
     return $self-&gt;init( @params );
 }
</pre>
<p>We just create a new object as a blessed hashref of the class associated (from an earlier call to &quot;add_factory_type()&quot; or &quot;register_factory_type()&quot;) with $type and then call the &quot;init()&quot; method of that object. The &quot;init()&quot; method should return the object, or die on error.</p>
<p>If we do not get a class name from &quot;get_factory_class()&quot; we issue a &quot;factory_error()&quot; message which typically means we throw a &quot;die&quot;. However, if you've overridden &quot;factory_error()&quot; and do not die, this factory call will return &quot;undef&quot;.</p>
<p><b>get_factory_class( </b><b>$object_type</b><b> )</b></p>
<p>Usually called from a constructor when you want to lookup a class by a type and create a new object of $object_type. If $object_type is associated with a class and that class has already been included, the class is returned. If $object_type is registered with a class (not yet included), then we try to &quot;require&quot; the class. Any errors on the &quot;require&quot; bubble up to the caller. If there are no errors, the class is returned.</p>
<p>Returns: name of class. If a class matching $object_type is not found or cannot be &quot;require&quot;d, then a &quot;die()&quot; (or more specifically, a &quot;factory_error()&quot;) is thrown.</p>
<p><b>add_factory_type( </b><b>$object_type</b><b>, </b><b>$object_class</b><b> )</b></p>
<p>Tells the factory to dynamically add a new type to its stable and brings in the class implementing that type using &quot;require&quot;. After running this the factory class will be able to create new objects of type $object_type.</p>
<p>Returns: name of class added if successful. If the proper parameters are not given or if we cannot find $object_class in @INC, then we call &quot;factory_error()&quot;. A &quot;factory_log()&quot; message is issued if the type has already been added.</p>
<p><b>register_factory_type( </b><b>$object_type</b><b>, </b><b>$object_class</b><b> )</b></p>
<p>Tells the factory to register a new factory type. This type will be dynamically included (using &quot;add_factory_type()&quot; at the first request for an instance of that type.</p>
<p>Returns: name of class registered if successful. If the proper parameters are not given then we call &quot;factory_error()&quot;. A &quot;factory_log()&quot; message is issued if the type has already been registered.</p>
<p><b>remove_factory_type( </b><b>@object_types</b><b> )</b></p>
<p>Removes a factory type from the factory. This is the opposite of &quot;add_factory_type()&quot;. No return value.</p>
<p>Removing a factory type is useful if a subclass of the factory wants to redefine the mapping for the factory type. &quot;add_factory_type()&quot; doesn't allow overriding a factory type, so you have to remove it first.</p>
<p><b>unregister_factory_type( </b><b>@object_types</b><b> )</b></p>
<p>Unregisters a factory type from the factory. This is the opposite of &quot;register_factory_type()&quot;. No return value.</p>
<p>Unregistering a factory type is useful if a subclass of the factory wants to redefine the mapping for the factory type. &quot;register_factory_type()&quot; doesn't allow overriding a factory type, so you have to unregister it first.</p>
<p><b>get_factory_type_for( </b><b>$class</b><b> )</b></p>
<p>Takes an object or a class name string and returns the factory type that is used to construct that class. Returns undef if there is no such factory type.</p>
<p><b></b><b>get_loaded_classes()</b><b></b></p>
<p>Returns a sorted list of the currently loaded classes. If no classes have been loaded yet, returns an empty list.</p>
<p><b></b><b>get_loaded_types()</b><b></b></p>
<p>Returns a sorted list of the currently loaded types. If no classes have been loaded yet, returns an empty list.</p>
<p><b></b><b>get_registered_classes()</b><b></b></p>
<p>Returns a sorted list of the classes that were ever registered. If no classes have been registered yet, returns an empty list.</p>
<p>Note that a class can be both registered and loaded since we do not clear out the registration once a registered class has been loaded on demand.</p>
<p><b>get_registered_class( </b><b>$factory_type</b><b> )</b></p>
<p>Returns a registered class given a factory type. If no class of type $factory_type is registered, returns undef. If no classes have been registered yet, returns undef.</p>
<p><b></b><b>get_registered_types()</b><b></b></p>
<p>Returns a sorted list of the types that were ever registered. If no types have been registered yet, returns an empty list.</p>
<p>Note that a type can be both registered and loaded since we do not clear out the registration once a registered type has been loaded on demand.</p>
<p><b>factory_log( </b><b>@message</b><b> )</b></p>
<p>Used internally instead of &quot;warn&quot; so subclasses can override. Default implementation just uses &quot;warn&quot;.</p>
<p><b>factory_error( </b><b>@message</b><b> )</b></p>
<p>Used internally instead of &quot;die&quot; so subclasses can override. Default implementation just uses &quot;die&quot;.</p> <h3>Implementation Methods</h3>
<p>If your implementations -- objects the factory creates -- also inherit from the factory they can do a little introspection and tell you where they came from. (Inheriting from the factory is a common usage: the SYNOPSIS example does it.)</p>
<p>All methods here can be called on either a class or an object.</p>
<p><b></b><b>get_my_factory()</b><b></b></p>
<p>Returns the factory class used to create this object or instances of this class. If this class (or object class) hasn't been registered with the factory it returns undef.</p>
<p>So with our SYNOPSIS example we could do:</p>

<pre> my $custom_object = My::Factory-&gt;new( 'custom' );
 print &quot;Object was created by factory &quot;,
       &quot;'&quot;, $custom_object-&gt;get_my_factory, &quot;';
</pre>
<p>which would print:</p>

<pre> Object was created by factory 'My::Factory'
</pre>
<p><b></b><b>get_my_factory_type()</b><b></b></p>
<p>Returns the type used to by the factory create this object or instances of this class. If this class (or object class) hasn't been registered with the factory it returns undef.</p>
<p>So with our SYNOPSIS example we could do:</p>

<pre> my $custom_object = My::Factory-&gt;new( 'custom' );
 print &quot;Object is of type &quot;,
       &quot;'&quot;, $custom_object-&gt;get_my_factory_type, &quot;'&quot;;
</pre>
<p>which would print:</p>

<pre> Object is of type 'custom'
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2007 Chris Winters. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>&quot;Design Patterns&quot;, by Erich Gamma, Richard Helm, Ralph Johnson and John Vlissides. Addison Wesley Longman, 1995. Specifically, the 'Factory Method' pattern, pp. 107-116.</p> <h2>AUTHORS</h2>
<p>Fred Moyer &lt;fred@redhotpenguin.com&gt; is the current maintainer.</p>
<p>Chris Winters &lt;chris@cwinters.com&gt;</p>
<p>Eric Andreychek &lt;eric@openthought.net&gt; implemented overridable log/error capability and prodded the module into a simpler design.</p>
<p>Srdjan Jankovic &lt;srdjan@catalyst.net.nz&gt; contributed the idea for '<b>get_my_factory()</b>' and '<b>get_my_factory_type()</b>'</p>
<p>Sebastian Knapp &lt;giftnuss@netscape.net&gt; contributed the idea for '<b>get_registered_class()</b>'</p>
<p>Marcel Gruenauer &lt;marcel@cpan.org&gt; contributed the methods <b>remove_factory_type()</b> and <b>unregister_factory_type()</b>.</p>

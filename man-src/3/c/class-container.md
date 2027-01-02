---
title: "Class::Container(3)"
name: "class-container"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-container/"
description: "Class::Container – Glues object frameworks together transparently"
---

<p>Class::Container – Glues object frameworks together transparently</p> <h2>VERSION</h2>
<p>version 0.13</p> <h2>SYNOPSIS</h2>
<pre><code> package Car;
 use Class::Container;
 @ISA = qw(Class::Container);
 
 __PACKAGE__-&gt;valid_params
   (
    paint  =&gt; {default =&gt; 'burgundy'},
    style  =&gt; {default =&gt; 'coupe'},
    windshield =&gt; {isa =&gt; 'Glass'},
    radio  =&gt; {isa =&gt; 'Audio::Device'},
   );
 
 __PACKAGE__-&gt;contained_objects
   (
    windshield =&gt; 'Glass::Shatterproof',
    wheel      =&gt; { class =&gt; 'Vehicle::Wheel',
                    delayed =&gt; 1 },
    radio      =&gt; 'Audio::MP3',
   );
 
 sub new {
   my $package = shift;
   
   # 'windshield' and 'radio' objects are created automatically by
   # SUPER::new()
   my $self = $package-&gt;SUPER::new(@_);
   
   $self-&gt;{right_wheel} = $self-&gt;create_delayed_object('wheel');
   ... do any more initialization here ...
   return $self;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This class facilitates building frameworks of several classes that inter-operate. It was first designed and built for &quot;HTML::Mason&quot;, in which the Compiler, Lexer, Interpreter, Resolver, Component, Buffer, and several other objects must create each other transparently, passing the appropriate parameters to the right class, possibly substituting other subclasses for any of these objects.</p>
<p>The main features of &quot;Class::Container&quot; are:</p>
<ul> <li>Explicit declaration of containment relationships (aggregation, factory creation, etc.)</li> <li>Declaration of constructor parameters accepted by each member in a class framework</li> <li>Transparent passing of constructor parameters to the class that needs them</li> <li>Ability to create one (automatic) or many (manual) contained objects automatically and transparently</li>
</ul> <h3>Scenario</h3>
<p>Suppose you've got a class called &quot;Parent&quot;, which contains an object of the class &quot;Child&quot;, which in turn contains an object of the class &quot;GrandChild&quot;. Each class creates the object that it contains. Each class also accepts a set of named parameters in its &quot;new()&quot; method. Without using &quot;Class::Container&quot;, &quot;Parent&quot; will have to know all the parameters that &quot;Child&quot; takes, and &quot;Child&quot; will have to know all the parameters that &quot;GrandChild&quot; takes. And some of the parameters accepted by &quot;Parent&quot; will really control aspects of &quot;Child&quot; or &quot;GrandChild&quot;. Likewise, some of the parameters accepted by &quot;Child&quot; will really control aspects of &quot;GrandChild&quot;. So, what happens when you decide you want to use a &quot;GrandDaughter&quot; class instead of the generic &quot;GrandChild&quot;? &quot;Parent&quot; and &quot;Child&quot; must be modified accordingly, so that any additional parameters taken by &quot;GrandDaughter&quot; can be accommodated. This is a pain - the kind of pain that object-oriented programming was supposed to shield us from.</p>
<p>Now, how can &quot;Class::Container&quot; help? Using &quot;Class::Container&quot;, each class (&quot;Parent&quot;, &quot;Child&quot;, and &quot;GrandChild&quot;) will declare what arguments they take, and declare their relationships to the other classes (&quot;Parent&quot; creates/contains a &quot;Child&quot;, and &quot;Child&quot; creates/contains a &quot;GrandChild&quot;). Then, when you create a &quot;Parent&quot; object, you can pass &quot;Parent-&gt;new()&quot; all the parameters for all three classes, and they will trickle down to the right places. Furthermore, &quot;Parent&quot; and &quot;Child&quot; won't have to know anything about the parameters of its contained objects. And finally, if you replace &quot;GrandChild&quot; with &quot;GrandDaughter&quot;, no changes to &quot;Parent&quot; or &quot;Child&quot; will likely be necessary.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Any class that inherits from &quot;Class::Container&quot; should also inherit its &quot;new()&quot; method. You can do this simply by omitting it in your class, or by calling &quot;SUPER::new(@_)&quot; as indicated in the SYNOPSIS. The &quot;new()&quot; method ensures that the proper parameters and objects are passed to the proper constructor methods.</p>
<p>At the moment, the only possible constructor method is &quot;new()&quot;. If you need to create other constructor methods, they should call &quot;new()&quot; internally.</p> <h3>__PACKAGE__-&gt;<b>contained_objects()</b></h3>
<p>This class method is used to register what other objects, if any, a given class creates. It is called with a hash whose keys are the parameter names that the contained class's constructor accepts, and whose values are the default class to create an object of.</p>
<p>For example, consider the &quot;HTML::Mason::Compiler&quot; class, which uses the following code:</p>

<pre>  __PACKAGE__-&gt;contained_objects( lexer =&gt; 'HTML::Mason::Lexer' );
</pre>
<p>This defines the relationship between the &quot;HTML::Mason::Compiler&quot; class and the class it creates to go in its &quot;lexer&quot; slot. The &quot;HTML::Mason::Compiler&quot; class &quot;has a&quot; &quot;lexer&quot;. The &quot;HTML::Mason::Compiler-&gt;new()&quot; method will accept a &quot;lexer&quot; parameter and, if no such parameter is given, an object of the &quot;HTML::Mason::Lexer&quot; class should be constructed.</p>
<p>We implement a bit of magic here, so that if &quot;HTML::Mason::Compiler-&gt;new()&quot; is called with a &quot;lexer_class&quot; parameter, it will load the indicated class (presumably a subclass of &quot;HTML::Mason::Lexer&quot;), instantiate a new object of that class, and use it for the Compiler's &quot;lexer&quot; object. We're also smart enough to notice if parameters given to &quot;HTML::Mason::Compiler-&gt;new()&quot; actually should go to the &quot;lexer&quot; contained object, and it will make sure that they get passed along.</p>
<p>Furthermore, an object may be declared as &quot;delayed&quot;, which means that an object <i>won't</i> be created when its containing class is constructed. Instead, these objects will be created &quot;on demand&quot;, potentially more than once. The constructors will still enjoy the automatic passing of parameters to the correct class. See the &quot;create_delayed_object()&quot; for more.</p>
<p>To declare an object as &quot;delayed&quot;, call this method like this:</p>

<pre>  __PACKAGE__-&gt;contained_objects( train =&gt; { class =&gt; 'Big::Train',
                                             delayed =&gt; 1 } );
</pre> <h3>__PACKAGE__-&gt;valid_params(...)</h3>
<p>Specifies the parameters accepted by this class's &quot;new()&quot; method as a set of key/value pairs. Any parameters accepted by a superclass/subclass will also be accepted, as well as any parameters accepted by contained objects. This method is a get/set accessor method, so it returns a reference to a hash of these key/value pairs. As a special case, if you wish to set the valid params to an empty set and you previously set it to a non-empty set, you may call &quot;__PACKAGE__-&gt;valid_params(undef)&quot;.</p>
<p>&quot;valid_params()&quot; is called with a hash that contains parameter names as its keys and validation specifications as values. This validation specification is largely the same as that used by the &quot;Params::Validate&quot; module, because we use &quot;Params::Validate&quot; internally.</p>
<p>As an example, consider the following situation:</p>

<pre>  use Class::Container;
  use Params::Validate qw(:types);
  __PACKAGE__-&gt;valid_params
      (
       allow_globals        =&gt; { type =&gt; ARRAYREF, parse =&gt; 'list',   default =&gt; [] },
       default_escape_flags =&gt; { type =&gt; SCALAR,   parse =&gt; 'string', default =&gt; '' },
       lexer                =&gt; { isa =&gt; 'HTML::Mason::Lexer' },
       preprocess           =&gt; { type =&gt; CODEREF,  parse =&gt; 'code',   optional =&gt; 1 },
       postprocess_perl     =&gt; { type =&gt; CODEREF,  parse =&gt; 'code',   optional =&gt; 1 },
       postprocess_text     =&gt; { type =&gt; CODEREF,  parse =&gt; 'code',   optional =&gt; 1 },
      );
  
  __PACKAGE__-&gt;contained_objects( lexer =&gt; 'HTML::Mason::Lexer' );
</pre>
<p>The &quot;type&quot;, &quot;default&quot;, and &quot;optional&quot; parameters are part of the validation specification used by &quot;Params::Validate&quot;. The various constants used, &quot;ARRAYREF&quot;, &quot;SCALAR&quot;, etc. are all exported by &quot;Params::Validate&quot;. This means that any of these six parameter names, plus the &quot;lexer_class&quot; parameter (because of the &quot;contained_objects()&quot; specification given earlier), are valid arguments to the Compiler's &quot;new()&quot; method.</p>
<p>Note that there are also some &quot;parse&quot; attributes declared. These have nothing to do with &quot;Class::Container&quot; or &quot;Params::Validate&quot; - any extra entries like this are simply ignored, so you are free to put extra information in the specifications as long as it doesn't overlap with what &quot;Class::Container&quot; or &quot;Params::Validate&quot; are looking for.</p> <h3>$self-&gt;<b>create_delayed_object()</b></h3>
<p>If a contained object was declared with &quot;delayed =&gt; 1&quot;, use this method to create an instance of the object. Note that this is an object method, not a class method:</p>

<pre>   my $foo =       $self-&gt;create_delayed_object('foo', ...); # YES!
   my $foo = __PACKAGE__-&gt;create_delayed_object('foo', ...); # NO!
</pre>
<p>The first argument should be a key passed to the &quot;contained_objects()&quot; method. Any additional arguments will be passed to the &quot;new()&quot; method of the object being created, overriding any parameters previously passed to the container class constructor. (Could I possibly be more alliterative? Veni, vedi, vici.)</p> <h3>$self-&gt;delayed_object_params($name, [params])</h3>
<p>Allows you to adjust the parameters that will be used to create any delayed objects in the future. The first argument specifies the &quot;name&quot; of the object, and any additional arguments are key-value pairs that will become parameters to the delayed object.</p>
<p>When called with only a $name argument and no list of parameters to set, returns a hash reference containing the parameters that will be passed when creating objects of this type.</p> <h3>$self-&gt;delayed_object_class($name)</h3>
<p>Returns the class that will be used when creating delayed objects of the given name. Use this sparingly - in most situations you shouldn't care what the class is.</p> <h3>__PACKAGE__-&gt;<b>decorates()</b></h3>
<p>Version 0.09 of Class::Container added [as yet experimental] support for so-called &quot;decorator&quot; relationships, using the term as defined in <i>Design Patterns</i> by Gamma, et al. (the Gang of Four book). To declare a class as a decorator of another class, simply set @ISA to the class which will be decorated, and call the decorator class's &quot;decorates()&quot; method.</p>
<p>Internally, this will ensure that objects are instantiated as decorators. This means that you can mix &amp; match extra add-on functionality classes much more easily.</p>
<p>In the current implementation, if only a single decoration is used on an object, it will be instantiated as a simple subclass, thus avoiding a layer of indirection.</p> <h3>$self-&gt;<b>validation_spec()</b></h3>
<p>Returns a hash reference suitable for passing to the &quot;Params::Validate&quot; &quot;validate&quot; function. Does <i>not</i> include any arguments that can be passed to contained objects.</p> <h3>$class-&gt;allowed_params(\%args)</h3>
<p>Returns a hash reference of every parameter this class will accept, <i>including</i> parameters it will pass on to its own contained objects. The keys are the parameter names, and the values are their corresponding specifications from their &quot;valid_params()&quot; definitions. If a parameter is used by both the current object and one of its contained objects, the specification returned will be from the container class, not the contained.</p>
<p>Because the parameters accepted by &quot;new()&quot; can vary based on the parameters <i>passed</i> to &quot;new()&quot;, you can pass any parameters to the &quot;allowed_params()&quot; method too, ensuring that the hash you get back is accurate.</p> <h3>$self-&gt;<b>container()</b></h3>
<p>Returns the object that created you. This is remembered by storing a reference to that object, so we use the &quot;Scalar::Utils&quot; &quot;weakref()&quot; function to avoid persistent circular references that would cause memory leaks. If you don't have &quot;Scalar::Utils&quot; installed, we don't make these references in the first place, and calling &quot;container()&quot; will result in a fatal error.</p>
<p>If you weren't created by another object via &quot;Class::Container&quot;, &quot;container()&quot; returns &quot;undef&quot;.</p>
<p>In most cases you shouldn't care what object created you, so use this method sparingly.</p> <h3>$object-&gt;show_containers</h3> <h3>$package-&gt;show_containers</h3>
<p>This method returns a string meant to describe the containment relationships among classes. You should not depend on the specific formatting of the string, because I may change things in a future release to make it prettier.</p>
<p>For example, the HTML::Mason code returns the following when you do &quot;$interp-&gt;show_containers&quot;:</p>

<pre> HTML::Mason::Interp=HASH(0x238944)
   resolver -&gt; HTML::Mason::Resolver::File
   compiler -&gt; HTML::Mason::Compiler::ToObject
     lexer -&gt; HTML::Mason::Lexer
   request -&gt; HTML::Mason::Request (delayed)
     buffer -&gt; HTML::Mason::Buffer (delayed)
</pre>
<p>Currently, containment is shown by indentation, so the Interp object contains a resolver and a compiler, and a delayed request (or several delayed requests). The compiler contains a lexer, and each request contains a delayed buffer (or several delayed buffers).</p> <h3>$object-&gt;dump_parameters</h3>
<p>Returns a hash reference containing a set of parameters that should be sufficient to re-create the given object using its class's &quot;new()&quot; method. This is done by fetching the current value for each declared parameter (i.e. looking in $object for hash entries of the same name), then recursing through all contained objects and doing the same.</p>
<p>A few words of caution here. First, the dumped parameters represent the <i>current</i> state of the object, not the state when it was originally created.</p>
<p>Second, a class's declared parameters may not correspond exactly to its data members, so it might not be possible to recover the former from the latter. If it's possible but requires some manual fudging, you can override this method in your class, something like so:</p>

<pre> sub dump_parameters {
   my $self = shift;
   my $dump = $self-&gt;SUPER::dump_parameters();
   
   # Perform fudgery
   $dump-&gt;{incoming} = $self-&gt;{_private};
   delete $dump-&gt;{superfluous};
   return $dump;
 }
</pre> <h2>SEE ALSO</h2>
<p>Params::Validate</p> <h2>AUTHOR</h2>
<p>Originally by Ken Williams &lt;ken@mathforum.org&gt; and Dave Rolsky &lt;autarch@urth.org&gt; for the HTML::Mason project. Important feedback contributed by Jonathan Swartz &lt;swartz@pobox.com&gt;. Extended by Ken Williams for the AI::Categorizer project.</p>
<p>Currently maintained by Ken Williams.</p> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

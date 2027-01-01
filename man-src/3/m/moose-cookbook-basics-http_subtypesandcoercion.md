---
title: "Moose::Cookbook::Basics::HTTP_SubtypesAndCoercion(3)"
name: "moose-cookbook-basics-http_subtypesandcoercion"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-basics-http_subtypesandcoercion/"
description: "Moose::Cookbook::Basics::HTTP_SubtypesAndCoercion – Demonstrates subtypes and coercion use HTTP-related classes (Request, Protocol, etc.)"
---

<p>Moose::Cookbook::Basics::HTTP_SubtypesAndCoercion – Demonstrates subtypes and coercion use HTTP-related classes (Request, Protocol, etc.)</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package Request;
  use Moose;
  use Moose::Util::TypeConstraints;
  use HTTP::Headers  ();
  use Params::Coerce ();
  use URI            ();
  subtype 'My::Types::HTTP::Headers' =&gt; as class_type('HTTP::Headers');
  coerce 'My::Types::HTTP::Headers'
      =&gt; from 'ArrayRef'
          =&gt; via { HTTP::Headers-&gt;new( @{$_} ) }
      =&gt; from 'HashRef'
          =&gt; via { HTTP::Headers-&gt;new( %{$_} ) };
  subtype 'My::Types::URI' =&gt; as class_type('URI');
  coerce 'My::Types::URI'
      =&gt; from 'Object'
          =&gt; via { $_-&gt;isa('URI')
                   ? $_
                   : Params::Coerce::coerce( 'URI', $_ ); }
      =&gt; from 'Str'
          =&gt; via { URI-&gt;new( $_, 'http' ) };
  subtype 'Protocol'
      =&gt; as 'Str'
      =&gt; where { /^HTTP\/[0-9]\.[0-9]$/ };
  has 'base' =&gt; ( is =&gt; 'rw', isa =&gt; 'My::Types::URI', coerce =&gt; 1 );
  has 'uri'  =&gt; ( is =&gt; 'rw', isa =&gt; 'My::Types::URI', coerce =&gt; 1 );
  has 'method'   =&gt; ( is =&gt; 'rw', isa =&gt; 'Str' );
  has 'protocol' =&gt; ( is =&gt; 'rw', isa =&gt; 'Protocol' );
  has 'headers'  =&gt; (
      is      =&gt; 'rw',
      isa     =&gt; 'My::Types::HTTP::Headers',
      coerce  =&gt; 1,
      default =&gt; sub { HTTP::Headers-&gt;new }
  );</code></pre><h2>DESCRIPTION</h2>
<p>This recipe introduces type coercions, which are defined with the &quot;coerce&quot; sugar function. Coercions are attached to existing type constraints, and define a (one-way) transformation from one type to another.</p>
<p>This is very powerful, but it can also have unexpected consequences, so you have to explicitly ask for an attribute to be coerced. To do this, you must set the &quot;coerce&quot; attribute option to a true value.</p>
<p>First, we create the subtype to which we will coerce the other types:</p>

<pre>  subtype 'My::Types::HTTP::Headers' =&gt; as class_type('HTTP::Headers');
</pre>
<p>We are creating a subtype rather than using &quot;HTTP::Headers&quot; as a type directly. The reason we do this is that coercions are global, and a coercion defined for &quot;HTTP::Headers&quot; in our &quot;Request&quot; class would then be defined for <i>all</i> Moose-using classes in the current Perl interpreter. It's a best practice to avoid this sort of namespace pollution.</p>
<p>The &quot;class_type&quot; sugar function is simply a shortcut for this:</p>

<pre>  subtype 'HTTP::Headers'
      =&gt; as 'Object'
      =&gt; where { $_-&gt;isa('HTTP::Headers') };
</pre>
<p>Internally, Moose creates a type constraint for each Moose-using class, but for non-Moose classes, the type must be declared explicitly.</p>
<p>We could go ahead and use this new type directly:</p>

<pre>  has 'headers' =&gt; (
      is      =&gt; 'rw',
      isa     =&gt; 'My::Types::HTTP::Headers',
      default =&gt; sub { HTTP::Headers-&gt;new }
  );
</pre>
<p>This creates a simple attribute which defaults to an empty instance of HTTP::Headers.</p>
<p>The constructor for HTTP::Headers accepts a list of key-value pairs representing the HTTP header fields. In Perl, such a list could be stored in an ARRAY or HASH reference. We want our &quot;headers&quot; attribute to accept those data structures instead of an <b>HTTP::Headers</b> instance, and just do the right thing. This is exactly what coercion is for:</p>

<pre>  coerce 'My::Types::HTTP::Headers'
      =&gt; from 'ArrayRef'
          =&gt; via { HTTP::Headers-&gt;new( @{$_} ) }
      =&gt; from 'HashRef'
          =&gt; via { HTTP::Headers-&gt;new( %{$_} ) };
</pre>
<p>The first argument to &quot;coerce&quot; is the type <i>to</i> which we are coercing. Then we give it a set of &quot;from&quot;/&quot;via&quot; clauses. The &quot;from&quot; function takes some other type name and &quot;via&quot; takes a subroutine reference which actually does the coercion.</p>
<p>However, defining the coercion doesn't do anything until we tell Moose we want a particular attribute to be coerced:</p>

<pre>  has 'headers' =&gt; (
      is      =&gt; 'rw',
      isa     =&gt; 'My::Types::HTTP::Headers',
      coerce  =&gt; 1,
      default =&gt; sub { HTTP::Headers-&gt;new }
  );
</pre>
<p>Now, if we use an &quot;ArrayRef&quot; or &quot;HashRef&quot; to populate &quot;headers&quot;, it will be coerced into a new HTTP::Headers instance. With the coercion in place, the following lines of code are all equivalent:</p>

<pre>  $foo-&gt;headers( HTTP::Headers-&gt;new( bar =&gt; 1, baz =&gt; 2 ) );
  $foo-&gt;headers( [ 'bar', 1, 'baz', 2 ] );
  $foo-&gt;headers( { bar =&gt; 1, baz =&gt; 2 } );
</pre>
<p>As you can see, careful use of coercions can produce a very open interface for your class, while still retaining the &quot;safety&quot; of your type constraint checks. (1)</p>
<p>Our next coercion shows how we can leverage existing CPAN modules to help implement coercions. In this case we use Params::Coerce.</p>
<p>Once again, we need to declare a class type for our non-Moose URI class:</p>

<pre>  subtype 'My::Types::URI' =&gt; as class_type('URI');
</pre>
<p>Then we define the coercion:</p>

<pre>  coerce 'My::Types::URI'
      =&gt; from 'Object'
          =&gt; via { $_-&gt;isa('URI')
                   ? $_
                   : Params::Coerce::coerce( 'URI', $_ ); }
      =&gt; from 'Str'
          =&gt; via { URI-&gt;new( $_, 'http' ) };
</pre>
<p>The first coercion takes any object and makes it a &quot;URI&quot; object. The coercion system isn't that smart, and does not check if the object is already a URI, so we check for that ourselves. If it's not a URI already, we let Params::Coerce do its magic, and we just use its return value.</p>
<p>If Params::Coerce didn't return a URI object (for whatever reason), Moose would throw a type constraint error.</p>
<p>The other coercion takes a string and converts it to a URI. In this case, we are using the coercion to apply a default behavior, where a string is assumed to be an &quot;http&quot; URI.</p>
<p>Finally, we need to make sure our attributes enable coercion.</p>

<pre>  has 'base' =&gt; ( is =&gt; 'rw', isa =&gt; 'My::Types::URI', coerce =&gt; 1 );
  has 'uri'  =&gt; ( is =&gt; 'rw', isa =&gt; 'My::Types::URI', coerce =&gt; 1 );
</pre>
<p>Re-using the coercion lets us enforce a consistent API across multiple attributes.</p> <h2>CONCLUSION</h2>
<p>This recipe showed the use of coercions to create a more flexible and DWIM-y API. Like any powerful feature, we recommend some caution. Sometimes it's better to reject a value than just guess at how to DWIM.</p>
<p>We also showed the use of the &quot;class_type&quot; sugar function as a shortcut for defining a new subtype of &quot;Object&quot;.</p> <h2>FOOTNOTES</h2>
<dl> 
<dt>(1)</dt> 
<dd>This particular example could be safer. Really we only want to coerce an array with an <i>even</i> number of elements. We could create a new &quot;EvenElementArrayRef&quot; type, and then coerce from that type, as opposed to a plain &quot;ArrayRef&quot;</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

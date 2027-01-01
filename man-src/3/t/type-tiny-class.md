---
title: "Type::Tiny::Class(3)"
name: "type-tiny-class"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-class/"
description: "Type::Tiny::Class – type constraints based on the \"isa\" method"
---

<p>Type::Tiny::Class – type constraints based on the &quot;isa&quot; method</p> <h2>SYNOPSIS</h2>
<p>Using via Types::Standard:</p><pre><code>  package Local::Horse {
    use Moo;
    use Types::Standard qw( Str InstanceOf );
    
    has name =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; Str,
    );
    
    has owner =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; InstanceOf[ 'Local::Person' ],
      default  =&gt; sub { Local::Person-&gt;new },
    );
  }</code></pre><p>Using Type::Tiny::Class's export feature:</p><pre><code>  package Local::Horse {
    use Moo;
    use Types::Standard qw( Str );
    use Type::Tiny::Class 'Local::Person';
    
    has name =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; Str,
    );
    
    has owner =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; LocalPerson,
      default  =&gt; sub { LocalPerson-&gt;new },
    );
  }</code></pre><p>Using Type::Tiny::Class's object-oriented interface:</p><pre><code>  package Local::Horse {
    use Moo;
    use Types::Standard qw( Str );
    use Type::Tiny::Class;
    
    my $Person = Type::Tiny::Class-&gt;new( class =&gt; 'Local::Person' );
    
    has name =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; Str,
    );
    
    has owner =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; $Person,
      default  =&gt; sub { $Person-&gt;new },
    );
  }</code></pre><p>Using Type::Utils's functional interface:</p><pre><code>  package Local::Horse {
    use Moo;
    use Types::Standard qw( Str );
    use Type::Utils;
    
    my $Person = class_type 'Local::Person';
    
    has name =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; Str,
    );
    
    has owner =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; $Person,
      default  =&gt; sub { $Person-&gt;new },
    );
  }</code></pre><h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>Type constraints of the general form &quot;{ $_-&gt;isa(&quot;Some::Class&quot;) }&quot;.</p>
<p>This package inherits from Type::Tiny; see that for most documentation. Major differences are listed below:</p> <h3>Constructor</h3>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>When the constructor is called on an <i>instance</i> of Type::Tiny::Class, it passes the call through to the constructor of the class for the constraint. So for example:  <pre>   my $type = Type::Tiny::Class-&gt;new(class =&gt; &quot;Foo::Bar&quot;);
   my $obj  = $type-&gt;new(hello =&gt; &quot;World&quot;);
   say ref($obj);   # prints &quot;Foo::Bar&quot;
    </pre> <p>This little bit of DWIM was borrowed from MooseX::Types::TypeDecorator, but Type::Tiny doesn't take the idea quite as far.</p> </dd>
</dl> <h3>Attributes</h3>
<dl> 
<dt>&quot;class&quot;</dt> 
<dd>The class for the constraint.</dd> 
<dt>&quot;constraint&quot;</dt> 
<dd>Unlike Type::Tiny, you <i>cannot</i> pass a constraint coderef to the constructor. Instead rely on the default.</dd> 
<dt>&quot;inlined&quot;</dt> 
<dd>Unlike Type::Tiny, you <i>cannot</i> pass an inlining coderef to the constructor. Instead rely on the default.</dd> 
<dt>&quot;parent&quot;</dt> 
<dd>Parent is automatically calculated, and cannot be passed to the constructor.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;plus_constructors($source, $method_name)&quot;</dt> 
<dd>Much like &quot;plus_coercions&quot; but adds coercions that go via a constructor. (In fact, this is implemented as a wrapper for &quot;plus_coercions&quot;.) <p>Example:</p>  <pre>   package MyApp::Minion;
   
   use Moose; extends &quot;MyApp::Person&quot;;
   
   use Types::Standard qw( HashRef Str );
   use Type::Utils qw( class_type );
   
   my $Person = class_type({ class =&gt; &quot;MyApp::Person&quot; });
   
   has boss =&gt; (
      is     =&gt; &quot;ro&quot;,
      isa    =&gt; $Person-&gt;plus_constructors(
         HashRef,     &quot;new&quot;,
         Str,         &quot;_new_from_name&quot;,
      ),
      coerce =&gt; 1,
   );
   
   package main;
   
   MyApp::Minion-&gt;new(
      ...,
      boss =&gt; &quot;Bob&quot;,  ## via MyApp::Person-&gt;_new_from_name
   );
   
   MyApp::Minion-&gt;new(
      ...,
      boss =&gt; { name =&gt; &quot;Bob&quot; },  ## via MyApp::Person-&gt;new
   );
    </pre> <p>Because coercing &quot;HashRef&quot; via constructor is a common desire, if you call &quot;plus_constructors&quot; with no arguments at all, this is the default.</p>  <pre>   $classtype-&gt;plus_constructors(HashRef, &quot;new&quot;)
   $classtype-&gt;plus_constructors()  ## identical to above
    </pre> <p>This is handy for Moose/Mouse/Moo-based classes.</p> </dd> 
<dt>stringifies_to($constraint)</dt> 
<dd>See Type::Tiny::ConstrainedObject.</dd> 
<dt>numifies_to($constraint)</dt> 
<dd>See Type::Tiny::ConstrainedObject.</dd> 
<dt>&quot;with_attribute_values($attr1 =&gt; $constraint1, ...)&quot;</dt> 
<dd>See Type::Tiny::ConstrainedObject.</dd>
</dl> <h3>Exports</h3>
<p>Type::Tiny::Class can be used as an exporter.</p>

<pre>  use Type::Tiny::Class 'HTTP::Tiny';
</pre>
<p>This will export the following functions into your namespace:</p>
<dl> 
<dt>&quot;HTTPTiny&quot;</dt> 
 
<dt>is_HTTPTiny( $value )</dt> 
 
<dt>assert_HTTPTiny( $value )</dt> 
 
<dt>to_HTTPTiny( $value )</dt> 

</dl>
<p>You will also be able to use &quot;HTTPTiny-&gt;new(...)&quot; as a shortcut for &quot;HTTP::Tiny-&gt;new(...)&quot;.</p>
<p>Multiple types can be exported at once:</p>

<pre>  use Type::Tiny::Class qw( HTTP::Tiny LWP::UserAgent );
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Tiny::Manual.</p>
<p>Type::Tiny.</p>
<p>Moose::Meta::TypeConstraint::Class.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

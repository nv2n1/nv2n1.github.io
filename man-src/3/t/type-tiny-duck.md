---
title: "Type::Tiny::Duck(3)"
name: "type-tiny-duck"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-duck/"
description: "Type::Tiny::Duck – type constraints based on the \"can\" method"
---

<p>Type::Tiny::Duck – type constraints based on the &quot;can&quot; method</p> <h2>SYNOPSIS</h2>
<p>Using via Types::Standard:</p><pre><code>  package Logger {
    use Moo;
    use Types::Standard qw( HasMethods Bool );
    
    has debugging =&gt; ( is =&gt; 'rw', isa =&gt; Bool, default =&gt; 0 );
    has output    =&gt; ( is =&gt; 'ro', isa =&gt; HasMethods[ 'print' ] );
    
    sub warn {
      my ( $self, $message ) = @_;
      $self-&gt;output-&gt;print( "[WARNING] $message\n" );
    }
    
    sub debug {
      my ( $self, $message ) = @_;
      $self-&gt;output-&gt;print( "[DEBUG] $message\n" ) if $self-&gt;debugging;
    }
  }</code></pre><p>Using Type::Tiny::Duck's export feature:</p><pre><code>  package Logger {
    use Moo;
    use Types::Standard qw( Bool );
    use Type::Tiny::Duck Printable =&gt; [ 'print' ];
    
    has debugging =&gt; ( is =&gt; 'rw', isa =&gt; Bool, default =&gt; 0 );
    has output    =&gt; ( is =&gt; 'ro', isa =&gt; Printable );
    
    sub warn {
      my ( $self, $message ) = @_;
      $self-&gt;output-&gt;print( "[WARNING] $message\n" );
    }
    
    sub debug {
      my ( $self, $message ) = @_;
      $self-&gt;output-&gt;print( "[DEBUG] $message\n" ) if $self-&gt;debugging;
    }
  }</code></pre><p>Using Type::Tiny::Duck's object-oriented interface:</p><pre><code>  package Logger {
    use Moo;
    use Types::Standard qw( Bool );
    use Type::Tiny::Duck;
    
    my $Printable = Type::Type::Duck-&gt;new(
      name    =&gt; 'Printable',
      methods =&gt; [ 'print' ],
    );
    
    has debugging =&gt; ( is =&gt; 'rw', isa =&gt; Bool, default =&gt; 0 );
    has output    =&gt; ( is =&gt; 'ro', isa =&gt; $Printable );
    
    sub warn {
      my ( $self, $message ) = @_;
      $self-&gt;output-&gt;print( "[WARNING] $message\n" );
    }
    
    sub debug {
      my ( $self, $message ) = @_;
      $self-&gt;output-&gt;print( "[DEBUG] $message\n" ) if $self-&gt;debugging;
    }
  }</code></pre><h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>Type constraints of the general form &quot;{ $_-&gt;can(&quot;method&quot;) }&quot;.</p>
<p>The name refers to the saying, &quot;If it looks like a duck, swims like a duck, and quacks like a duck, then it probably is a duck&quot;. Duck typing can be a more flexible way of testing objects than relying on &quot;isa&quot;, as it allows people to easily substitute mock objects.</p>
<p>This package inherits from Type::Tiny; see that for most documentation. Major differences are listed below:</p> <h3>Constructors</h3>
<p>The &quot;new&quot; constructor from Type::Tiny still works, of course. But there is also:</p>
<dl> 
<dt>&quot;new_intersection( type_constraints =&gt; \@ducklings, %opts )&quot;</dt> 
<dd>Creates a new duck type constraint which is the intersection of existing duck type constraints. This allows the intersection of &quot;HasMethods['read']&quot; and &quot;HasMethods['write']&quot; to be simply &quot;HasMethods['read', 'write']&quot; instead of a complex union type constraint with two duck type constraints as its children.</dd>
</dl> <h3>Attributes</h3>
<dl> 
<dt>&quot;methods&quot;</dt> 
<dd>An arrayref of method names.</dd> 
<dt>&quot;constraint&quot;</dt> 
<dd>Unlike Type::Tiny, you <i>cannot</i> pass a constraint coderef to the constructor. Instead rely on the default.</dd> 
<dt>&quot;inlined&quot;</dt> 
<dd>Unlike Type::Tiny, you <i>cannot</i> pass an inlining coderef to the constructor. Instead rely on the default.</dd> 
<dt>&quot;parent&quot;</dt> 
<dd>Parent is always <b>Types::Standard::Object</b>, and cannot be passed to the constructor.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>stringifies_to($constraint)</dt> 
<dd>See Type::Tiny::ConstrainedObject.</dd> 
<dt>numifies_to($constraint)</dt> 
<dd>See Type::Tiny::ConstrainedObject.</dd> 
<dt>&quot;with_attribute_values($attr1 =&gt; $constraint1, ...)&quot;</dt> 
<dd>See Type::Tiny::ConstrainedObject.</dd>
</dl> <h3>Exports</h3>
<p>Type::Tiny::Duck can be used as an exporter.</p>

<pre>  use Type::Tiny::Duck HttpClient =&gt; [ 'get', 'post' ];
</pre>
<p>This will export the following functions into your namespace:</p>
<dl> 
<dt>&quot;HttpClient&quot;</dt> 
 
<dt>is_HttpClient( $value )</dt> 
 
<dt>assert_HttpClient( $value )</dt> 
 
<dt>to_HttpClient( $value )</dt> 

</dl>
<p>Multiple types can be exported at once:</p>

<pre>  use Type::Tiny::Duck (
    HttpClient   =&gt; [ 'get', 'post' ],
    FtpClient    =&gt; [ 'upload', 'download' ],
  );
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Tiny::Manual.</p>
<p>Type::Tiny.</p>
<p>Moose::Meta::TypeConstraint::DuckType.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

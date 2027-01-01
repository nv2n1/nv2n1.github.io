---
title: "Type::Tiny::Role(3)"
name: "type-tiny-role"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-role/"
description: "Type::Tiny::Role – type constraints based on the \"DOES\" method"
---

<p>Type::Tiny::Role – type constraints based on the &quot;DOES&quot; method</p> <h2>SYNOPSIS</h2>
<p>Using via Types::Standard:</p><pre><code>  package Local::Horse {
    use Moo;
    use Types::Standard qw( Str ConsumerOf );
    
    has name =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; Str,
    );
    
    has owner =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; ConsumerOf[ 'Local::Traits::DoesOwnership' ],
      default  =&gt; sub { Local::Person-&gt;new },
    );
  }</code></pre><p>Using Type::Tiny::Class's export feature:</p><pre><code>  package Local::Horse {
    use Moo;
    use Types::Standard qw( Str );
    use Type::Tiny::Role (
      Owner =&gt; { role =&gt; 'Local::Traits::DoesOwnership' },
    );
    
    has name =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; Str,
    );
    
    has owner =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; Owner,
      default  =&gt; sub { Local::Person-&gt;new },
    );
  }</code></pre><p>Using Type::Tiny::Role's object-oriented interface:</p><pre><code>  package Local::Horse {
    use Moo;
    use Types::Standard qw( Str );
    use Type::Tiny::Class;
    
    my $Owner = Type::Tiny::Role-&gt;new(
      role =&gt; 'Local::Traits::DoesOwnership',
    );
    
    has name =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; Str,
    );
    
    has owner =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; $Owner,
      default  =&gt; sub { Local::Person-&gt;new },
    );
  }</code></pre><p>Using Type::Utils's functional interface:</p><pre><code>  package Local::Horse {
    use Moo;
    use Types::Standard qw( Str );
    use Type::Utils;
    
    my $Owner = role_type 'Local::Traits::DoesOwnership';
    
    has name =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; Str,
    );
    
    has owner =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; $Owner,
      default  =&gt; sub { Local::Person-&gt;new },
    );
  }</code></pre><h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>Type constraints of the general form &quot;{ $_-&gt;DOES(&quot;Some::Role&quot;) }&quot;.</p>
<p>This package inherits from Type::Tiny; see that for most documentation. Major differences are listed below:</p> <h3>Attributes</h3>
<dl> 
<dt>&quot;role&quot;</dt> 
<dd>The role for the constraint. <p>Note that this package doesn't subscribe to any particular flavour of roles (Moose::Role, Mouse::Role, Moo::Role, Role::Tiny, etc). It simply trusts the object's &quot;DOES&quot; method (see UNIVERSAL).</p> </dd> 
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
<p>Type::Tiny::Role can be used as an exporter.</p>

<pre>  use Type::Tiny::Role 'MyApp::Printable';
</pre>
<p>This will export the following functions into your namespace:</p>
<dl> 
<dt>&quot;MyAppPrintable&quot;</dt> 
 
<dt>is_MyAppPrintable( $value )</dt> 
 
<dt>assert_MyAppPrintable( $value )</dt> 
 
<dt>to_MyAppPrintable( $value )</dt> 

</dl>
<p>Multiple types can be exported at once:</p>

<pre>  use Type::Tiny::Role qw( MyApp::Printable MyApp::Sendable );
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Tiny::Manual.</p>
<p>Type::Tiny.</p>
<p>Moose::Meta::TypeConstraint::Role.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

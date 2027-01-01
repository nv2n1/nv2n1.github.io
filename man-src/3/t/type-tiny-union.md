---
title: "Type::Tiny::Union(3)"
name: "type-tiny-union"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-union/"
description: "Type::Tiny::Union – union type constraints"
---

<p>Type::Tiny::Union – union type constraints</p> <h2>SYNOPSIS</h2>
<p>Using via the "|" operator overload:</p><pre><code>  package Local::Stash {
    use Moo;
    use Types::Common qw( ArrayRef HashRef );
    
    has data =&gt; (
      is   =&gt; 'ro',
      isa  =&gt; HashRef | ArrayRef,
    );
  }
  
  my $x = Local::Stash-&gt;new( data =&gt; {} );  # ok
  my $y = Local::Stash-&gt;new( data =&gt; [] );  # ok</code></pre><p>Using Type::Tiny::Union's object-oriented interface:</p><pre><code>  package Local::Stash {
    use Moo;
    use Types::Common qw( ArrayRef HashRef );
    use Type::Tiny::Union;
    
    my $AnyData = Type::Tiny::Union-&gt;new(
      name             =&gt; 'AnyData',
      type_constraints =&gt; [ HashRef, ArrayRef ],
    );
    
    has data =&gt; (
      is   =&gt; 'ro',
      isa  =&gt; $AnyData,
    );
  }</code></pre><p>Using Type::Utils's functional interface:</p><pre><code>  package Local::Stash {
    use Moo;
    use Types::Common qw( ArrayRef HashRef );
    use Type::Utils;
    
    my $AnyData = union AnyData =&gt; [ HashRef, ArrayRef ];
    
    has data =&gt; (
      is   =&gt; 'ro',
      isa  =&gt; $AnyData,
    );
  }</code></pre><h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>Union type constraints.</p>
<p>This package inherits from Type::Tiny; see that for most documentation. Major differences are listed below:</p> <h3>Constructor</h3>
<p>The &quot;new&quot; constructor from Type::Tiny still works, of course. But there is also:</p>
<dl> 
<dt>new_by_overload(%attributes)</dt> 
<dd>Like the &quot;new&quot; constructor, but will sometimes return another type constraint which is not strictly an instance of Type::Tiny::Union, but still encapsulates the same meaning. This constructor is used by Type::Tiny's overloading of the &quot;|&quot; operator.</dd>
</dl> <h3>Attributes</h3>
<dl> 
<dt>&quot;type_constraints&quot;</dt> 
<dd>Arrayref of type constraints. <p>When passed to the constructor, if any of the type constraints in the union is itself a union type constraint, this is &quot;exploded&quot; into the new union.</p> </dd> 
<dt>&quot;constraint&quot;</dt> 
<dd>Unlike Type::Tiny, you <i>cannot</i> pass a constraint coderef to the constructor. Instead rely on the default.</dd> 
<dt>&quot;inlined&quot;</dt> 
<dd>Unlike Type::Tiny, you <i>cannot</i> pass an inlining coderef to the constructor. Instead rely on the default.</dd> 
<dt>&quot;parent&quot;</dt> 
<dd>Unlike Type::Tiny, you <i>cannot</i> pass an inlining coderef to the constructor. A parent will instead be automatically calculated.</dd> 
<dt>&quot;coercion&quot;</dt> 
<dd>You probably do not pass this to the constructor. (It's not currently disallowed, as there may be a use for it that I haven't thought of.) <p>The auto-generated default will be a Type::Coercion::Union object.</p> </dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>find_type_for($value)</dt> 
<dd>Returns the first individual type constraint in the union which $value passes.</dd> 
<dt>stringifies_to($constraint)</dt> 
<dd>See Type::Tiny::ConstrainedObject.</dd> 
<dt>numifies_to($constraint)</dt> 
<dd>See Type::Tiny::ConstrainedObject.</dd> 
<dt>&quot;with_attribute_values($attr1 =&gt; $constraint1, ...)&quot;</dt> 
<dd>See Type::Tiny::ConstrainedObject.</dd>
</dl> <h3>Overloading</h3>
<dl> 
<dt>•</dt> 
<dd>Arrayrefification calls &quot;type_constraints&quot;.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Tiny::Manual.</p>
<p>Type::Tiny.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

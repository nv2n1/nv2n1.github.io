---
title: "MooX::Traits(3)"
name: "moox-traits"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-traits/"
description: "MooX::Traits – automatically apply roles at object creation time"
---

<p>MooX::Traits – automatically apply roles at object creation time</p> <h2>SYNOPSIS</h2>
<p>Given some roles:</p><pre><code>   package Role;
   use Moo::Role;
   has foo =&gt; ( is =&gt; 'ro', required =&gt; 1 );</code></pre><p>And a class:</p><pre><code>   package Class;
   use Moo;
   with 'MooX::Traits';</code></pre><p>Apply the roles to the class:</p><pre><code>   my $class = Class-&gt;with_traits('Role');</code></pre><p>Then use your customized class:</p><pre><code>   my $object = $class-&gt;new( foo =&gt; 42 );
   $object-&gt;isa('Class'); # true
   $object-&gt;does('Role'); # true
   $object-&gt;foo; # 42</code></pre><h2>DESCRIPTION</h2>
<p>Was any of the SYNOPSIS unexpected? Basically, this module is the same thing as MooseX::Traits and MouseX::Traits, only for Moo. <i>Quelle surprise</i>, right?</p> <h3>Methods</h3>
<dl> 
<dt>&quot;$class-&gt;with_traits( @traits )&quot;</dt> 
<dd>Return a new class name with the traits applied.</dd> 
<dt>&quot;$class-&gt;new_with_traits(%args, traits =&gt; \@traits)&quot;</dt> 
<dd>&quot;new_with_traits&quot; can also take a hashref, e.g.:  <pre>   my $instance = $class-&gt;new_with_traits({ traits =&gt; \@traits, foo =&gt; 'bar' });
    </pre> <p>This method exists for compatibility with the MooseX and MouseX equivalents of this module, but generally speaking you should prefer to use &quot;with_traits&quot;.</p> </dd> 
<dt>&quot;$class-&gt;_trait_namespace&quot;</dt> 
<dd>This returns undef, but you can override it in your class to automatically prepend a namespace to supplied traits. <p>This differs slightly from the MooseX and MouseX versions of this module which have &quot;_trait_namespace&quot; as an attribute instead of a method.</p> </dd>
</dl> <h3>Compatibility</h3>
<p>Although called MooX::Traits, this module actually uses Role::Tiny, so doesn't really require Moo. If you use it in a non-Moo class, you should be able to safely consume any Role::Tiny-based traits.</p>
<p>If you use it in a Moo class, you should also be able to consume Moo::Role-based traits and Moose::Role-based traits.</p>
<p>Package::Variant and MooseX::Role::Parameterized roles should be usable; just provide a hashref of arguments:</p>

<pre>   $class-&gt;with_traits( $param_role =&gt; \%args )-&gt;new( ... )
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=MooX-Traits&gt;.</p> <h2>SEE ALSO</h2>
<p>MooX::Traits::Util.</p>
<p>Moo::Role, Role::Tiny.</p>
<p>MooseX::Traits, MouseX::Traits.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2014 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

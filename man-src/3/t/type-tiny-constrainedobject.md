---
title: "Type::Tiny::ConstrainedObject(3)"
name: "type-tiny-constrainedobject"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-constrainedobject/"
description: "Type::Tiny::ConstrainedObject – shared behaviour for Type::Tiny::Class, etc"
---

<p>Type::Tiny::ConstrainedObject – shared behaviour for Type::Tiny::Class, etc</p> <h2>STATUS</h2>
<p>This module is considered experiemental.</p> <h2>DESCRIPTION</h2> <h3>Methods</h3>
<p>The following methods exist for Type::Tiny::Class, Type::Tiny::Role, Type::Tiny::Duck, and any type constraints that inherit from &quot;Object&quot; or &quot;Overload&quot; in Types::Standard.</p>
<p>These methods will also work for Type::Tiny::Intersection if at least one of the types in the intersection provides these methods.</p>
<p>These methods will also work for Type::Tiny::Union if all of the types in the union provide these methods.</p>
<dl> 
<dt>stringifies_to($constraint)</dt> 
<dd>Generates a new child type constraint which checks the object's stringification against a constraint. For example:  <pre>   my $type  = Type::Tiny::Class-&gt;new(class =&gt; 'URI');
   my $child = $type-&gt;stringifies_to( StrMatch[qr/^http:/] );
   
   $child-&gt;assert_valid( URI-&gt;new(&quot;http://example.com/&quot;) );
    </pre> <p>In the above example, $child is a type constraint that checks objects are blessed into (or inherit from) the URI class, and when stringified (e.g. though overloading) the result matches the regular expression &quot;qr/^http:/&quot;.</p> <p>$constraint may be a type constraint, something that can be coerced to a type constraint (such as a coderef returning a boolean), a string of Perl code operating on $_, or a reference to a regular expression.</p> <p>So the following would work:</p>  <pre>   my $child = $type-&gt;stringifies_to( sub { qr/^http:/ } );
   my $child = $type-&gt;stringifies_to(       qr/^http:/   );
   my $child = $type-&gt;stringifies_to(       'm/^http:/'  );
   
   my $child = $type-&gt;where('&quot;$_&quot; =~ /^http:/');
    </pre> </dd> 
<dt>numifies_to($constraint)</dt> 
<dd>The same as &quot;stringifies_to&quot; but checks numification. <p>The following might be useful:</p>  <pre>   use Types::Standard qw(Int Overload);
   my $IntLike = Int | Overload-&gt;numifies_to(Int)
    </pre> </dd> 
<dt>&quot;with_attribute_values($attr1 =&gt; $constraint1, ...)&quot;</dt> 
<dd>This is best explained with an example:  <pre>   use Types::Common qw( InstanceOf StrMatch IntRange );
   
   my $person = InstanceOf['Local::Human'];
   my $woman  = $person-&gt;with_attribute_values(
      gender   =&gt; StrMatch[ qr/^F/i  ],
      age      =&gt; IntRange[ 18 =&gt; () ],
   );
   
   $woman-&gt;assert_valid($alice);
    </pre> <p>This assertion will firstly check that $alice is a Local::Human, then check that &quot;$alice-&gt;gender&quot; starts with an &quot;F&quot;, and lastly check that &quot;$alice-&gt;age&quot; is an integer at least 18.</p> <p>Again, constraints can be type constraints, coderefs, strings of Perl code, or regular expressions.</p> <p>Technically the &quot;attributes&quot; don't need to be Moo/Moose/Mouse attributes, but any methods which can be called with no parameters and return a scalar.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Tiny::Manual.</p>
<p>Type::Tiny.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2019-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

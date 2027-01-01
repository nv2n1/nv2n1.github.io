---
title: "Type::Tie(3)"
name: "type-tie"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tie/"
description: "Type::Tie – tie a variable to a type constraint"
---

<p>Type::Tie – tie a variable to a type constraint</p> <h2>SYNOPSIS</h2>
<p>Type::Tie is a response to this sort of problem...</p><pre><code>   use strict;
   use warnings;
   
   {
      package Local::Testing;
      use Moose;
      has numbers =&gt; ( is =&gt; "ro", isa =&gt; "ArrayRef[Num]" );
   }
   
   # Nice list of numbers.
   my @N = ( 1, 2, 3, 3.14159 );
   
   # Create an object with a reference to that list.
   my $object = Local::Testing-&gt;new(numbers =&gt; \@N);
   
   # Everything OK so far...
   
   # Now watch this!
   push @N, "Monkey!";
   print $object-&gt;dump;
   
   # Houston, we have a problem!</code></pre><p>Just declare @N like this:</p><pre><code>   use Type::Tie;
   use Types::Standard qw( Num );
   
   ttie my @N, Num, ( 1, 2, 3, 3.14159 );</code></pre><p>Now any attempt to add a non-numeric value to @N will die.</p><h2>DESCRIPTION</h2>
<p>This module exports a single function: &quot;ttie&quot;. &quot;ttie&quot; ties a variable to a type constraint, ensuring that whatever values stored in the variable will conform to the type constraint. If the type constraint has coercions, these will be used if necessary to ensure values assigned to the variable conform.</p>

<pre>   use Type::Tie;
   use Types::Standard qw( Int Num );
   
   ttie my $count, Int-&gt;plus_coercions(Num, 'int $_'), 0;
   
   print tied($count)-&gt;type, &quot;\n&quot;;   # 'Int'
   
   $count++;            # ok
   $count = 2;          # ok
   $count = 3.14159;    # ok, coerced to 3
   $count = &quot;Monkey!&quot;;  # dies
</pre>
<p>While the examples in documentation (and the test suite) show type constraints from Types::Standard, any type constraint objects supporting the Type::API interfaces should work. This includes:</p>
<ul> <li>Moose::Meta::TypeConstraint / MooseX::Types</li> <li>Mouse::Meta::TypeConstraint / MouseX::Types</li> <li>Specio</li> <li>Type::Tiny</li>
</ul>
<p>However, with Type::Tiny, you don't even need to &quot;use Type::Tie&quot;.</p>

<pre>   use Types::Standard qw( Int Num );
   
   tie my $count, Int-&gt;plus_coercions(Num, 'int $_'), 0;
   
   print tied($count)-&gt;type, &quot;\n&quot;;   # 'Int'
   
   $count++;            # ok
   $count = 2;          # ok
   $count = 3.14159;    # ok, coerced to 3
   $count = &quot;Monkey!&quot;;  # dies
</pre> <h3>Cloning tied variables</h3>
<p>If you clone tied variables with &quot;dclone&quot; from Storable, the clone will also be tied. The Clone module is also able to successfully clone tied variables. With other cloning techniques, your level of success may vary.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Type-Tiny&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::API, Type::Tiny, Type::Utils, Moose::Manual::Types, MooseX::Lexical::Types.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2018-2019, 2022-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

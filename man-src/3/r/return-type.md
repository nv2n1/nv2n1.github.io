---
title: "Return::Type(3)"
name: "return-type"
section: "3"
letter: "r"
url: "/docs/linux/man/3-return-type/"
description: "Return::Type – specify a return type for a function (optionally with coercion)"
---

<p>Return::Type – specify a return type for a function (optionally with coercion)</p> <h2>SYNOPSIS</h2>
<pre><code>   use Return::Type;
   use Types::Standard qw(Int);
   
   sub first_item :ReturnType(Int) {
      return $_[0];
   }
   
   my $answer = first_item(42, 43, 44);     # returns 42
   my $pie    = first_item(3.141592);       # throws an error!</code></pre><h2>DESCRIPTION</h2>
<p>Return::Type allows you to specify a return type for your subs. Type constraints from any Type::Tiny, MooseX::Types or MouseX::Types type library are supported.</p>
<p>The simple syntax for specifying a type constraint is shown in the &quot;SYNOPSIS&quot;. If the attribute is passed a single type constraint as shown, this will be applied to the return value if called in scalar context, and to each item in the returned list if called in list context. (If the sub is called in void context, type constraints are simply ignored.)</p>
<p>It is possible to specify different type constraints for scalar and list context:</p>

<pre>   sub foo :ReturnType(scalar =&gt; Int, list =&gt; HashRef[Num]) {
      if (wantarray) {
         return (pie =&gt; 3.141592);
      }
      else {
         return 42;
      }
   }
</pre>
<p>The return value is not type checked if the function is called in void context.</p>

<pre>   # Note that the ~Any type is the opposite of Any.
   # So all values will fail the type check.
   # That means that the following function can only
   # be called in void context.
   #
   sub foo :ReturnType(scalar =&gt; ~Any, list =&gt; ~Any) {
      ...;
   }
   
   # Shortcut for the above.
   #
   sub foo :ReturnType(Void) {
      ...;
   }
</pre>
<p>Note that because type constraint libraries are really aimed at validating scalars, the type constraint for the list is specified as a <i>hashref</i> of numbers and not a hash of numbers! For the purposes of validation against the type constraint, we slurp the returned list into a temporary arrayref or hashref.</p>
<p>For type constraints with coercions, you can also pass the option &quot;coerce =&gt; 1&quot;:</p>

<pre>   use Return::Type;
   use Types::Standard qw( Int Num );
   
   # Define a subtype of &quot;Int&quot; at compile time, which can
   # coerce from &quot;Num&quot; by rounding to nearest integer.
   use constant Rounded =&gt; Int-&gt;plus_coercions(Num, sub { int($_) });
   
   sub first_item :ReturnType(scalar =&gt; Rounded, coerce =&gt; 1) {
      return $_[0];
   }
   
   my $answer = first_item(42, 43, 44);     # returns 42
   my $pie    = first_item(3.141592);       # returns 3
</pre>
<p>The options &quot;coerce_scalar&quot; and &quot;coerce_list&quot; are also available if you wish to enable coercion only in particular contexts.</p> <h3>Power-user Inferface</h3>
<p>Rather than using the &quot;:ReturnType&quot; attribute, it's possible to wrap a coderef like this:</p>

<pre>   my $wrapped = Return::Type-&gt;wrap_sub($orig, %options);
</pre>
<p>The accepted options are &quot;scalar&quot;, &quot;list&quot;, &quot;coerce&quot;, &quot;coerce_list&quot;, and &quot;coerce_scalar&quot;, as per the attribute-based interface.</p>
<p>There is an additional option &quot;scope_upper&quot; which will load and use Scope::Upper so that things like &quot;caller&quot; used within the wrapped sub are unaware of being wrapped. This behaviour was the default prior to Return::Type 0.004, but is now optional and disabled by default.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Return-Type&gt;.</p> <h2>SUPPORT</h2>
<p><b>IRC:</b> support is available through in the <i>#moops</i> channel on irc.perl.org &lt;http://www.irc.perl.org/channels.html&gt;.</p> <h2>SEE ALSO</h2>
<p>Attribute::Contract, Sub::Filter, Sub::Contract.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

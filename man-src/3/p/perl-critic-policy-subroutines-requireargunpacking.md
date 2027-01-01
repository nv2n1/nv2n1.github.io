---
title: "Perl::Critic::Policy::Subroutines::RequireArgUnpacking(3)"
name: "perl-critic-policy-subroutines-requireargunpacking"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-subroutines-requireargunpacking/"
description: "Perl::Critic::Policy::Subroutines::RequireArgUnpacking – Always unpack \"@_\" first."
---

<p>Perl::Critic::Policy::Subroutines::RequireArgUnpacking – Always unpack &quot;@_&quot; first.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Subroutines that use @_ directly instead of unpacking the arguments to local variables first have two major problems. First, they are very hard to read. If you're going to refer to your variables by number instead of by name, you may as well be writing assembler code! Second, @_ contains aliases to the original variables! If you modify the contents of a @_ entry, then you are modifying the variable outside of your subroutine. For example:</p>

<pre>   sub print_local_var_plus_one {
       my ($var) = @_;
       print ++$var;
   }
   sub print_var_plus_one {
       print ++$_[0];
   }
   my $x = 2;
   print_local_var_plus_one($x); # prints &quot;3&quot;, $x is still 2
   print_var_plus_one($x);       # prints &quot;3&quot;, $x is now 3 !
   print $x;                     # prints &quot;3&quot;
</pre>
<p>This is spooky action-at-a-distance and is very hard to debug if it's not intentional and well-documented (like &quot;chop&quot; or &quot;chomp&quot;).</p>
<p>An exception is made for the usual delegation idiom &quot;$object-&gt;SUPER::something( @_ )&quot;. Only &quot;SUPER::&quot; and &quot;NEXT::&quot; are recognized (though this is configurable) and the argument list for the delegate must consist only of &quot;( @_ )&quot;.</p> <h2>CONFIGURATION</h2>
<p>This policy is lenient for subroutines which have &quot;N&quot; or fewer top-level statements, where &quot;N&quot; defaults to ZERO. You can override this to set it to a higher number with the &quot;short_subroutine_statements&quot; setting. This is very much not recommended but perhaps you REALLY need high performance. To do this, put entries in a <i>.perlcriticrc</i> file like this:</p>

<pre>  [Subroutines::RequireArgUnpacking]
  short_subroutine_statements = 2
</pre>
<p>By default this policy does not allow you to specify array subscripts when you unpack arguments (i.e. by an array slice or by referencing individual elements). Should you wish to permit this, you can do so using the &quot;allow_subscripts&quot; setting. This defaults to false. You can set it true like this:</p>

<pre>  [Subroutines::RequireArgUnpacking]
  allow_subscripts = 1
</pre>
<p>The delegation logic can be configured to allow delegation other than to &quot;SUPER::&quot; or &quot;NEXT::&quot;. The configuration item is &quot;allow_delegation_to&quot;, and it takes a space-delimited list of allowed delegates. If a given delegate ends in a double colon, anything in the given namespace is allowed. If it does not, only that subroutine is allowed. For example, to allow &quot;next::method&quot; from &quot;Class::C3&quot; and _delegate from the current namespace in addition to SUPER and NEXT, the following configuration could be used:</p>

<pre>  [Subroutines::RequireArgUnpacking]
  allow_delegation_to = next::method _delegate
</pre>
<p>Argument validation tools such as Params::Validate generate a closure which is used to unpack and validate the arguments of a subroutine. In order to recognize closures as a valid way to unpack arguments you must enable them explicitly:</p>

<pre>  [Subroutines::RequireArgUnpacking]
  allow_closures = 1
</pre> <h2>CAVEATS</h2>
<p>PPI doesn't currently detect anonymous subroutines, so we don't check those. This should just work when PPI gains that feature.</p>
<p>We don't check for @ARG, the alias for @_ from English.pm. That's deprecated anyway.</p> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2023 Chris Dolan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>

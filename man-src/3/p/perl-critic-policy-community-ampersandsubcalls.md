---
title: "Perl::Critic::Policy::Community::AmpersandSubCalls(3)"
name: "perl-critic-policy-community-ampersandsubcalls"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-ampersandsubcalls/"
description: "Perl::Critic::Policy::Community::AmpersandSubCalls – Don't use & to call subroutines"
---

<p>Perl::Critic::Policy::Community::AmpersandSubCalls – Don't use &amp; to call subroutines</p> <h2>DESCRIPTION</h2>
<p>Ampersands (&quot;&amp;&quot;) were once needed to call subroutines, but in modern Perl they are not only unnecessary but actually change the behavior from what you may expect. Calling a subroutine with an ampersand ignores the subroutine's prototype if any, which may change what arguments the subroutine receives. Additionally, calling a subroutine as &quot;&amp;foo;&quot; with no arguments will pass on the contents of @_ from the current subroutine, which may be quite surprising. Unless used intentionally for this behavior, the ampersand should simply be omitted.</p>

<pre>  my $value = &amp;foo();  # not ok
  my $sum = &amp;foo(1,2); # not ok
  my $value = foo();   # ok
  my $sum = foo 1,2;   # ok
</pre>
<p>This policy is a subclass of the core policy Perl::Critic::Policy::Subroutines::ProhibitAmpersandSigils, and performs the same function but in the &quot;community&quot; theme.</p> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>

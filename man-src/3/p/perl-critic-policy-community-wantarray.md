---
title: "Perl::Critic::Policy::Community::Wantarray(3)"
name: "perl-critic-policy-community-wantarray"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-wantarray/"
description: "Perl::Critic::Policy::Community::Wantarray – Don't write context-sensitive functions using wantarray"
---

<p>Perl::Critic::Policy::Community::Wantarray – Don't write context-sensitive functions using wantarray</p> <h2>DESCRIPTION</h2>
<p>Context-sensitive functions, while one way to write functions that DWIM (Do What I Mean), tend to instead lead to unexpected behavior when the function is accidentally used in a different context, especially if the function's behavior changes significantly based on context. This also can lead to vulnerabilities when a function is intended to be used as a scalar, but is used in a list, such as a hash constructor or function parameter list. Instead, functions should be explicitly documented to return either a scalar value or a list, so there is no potential for confusion or vulnerability.</p>

<pre>  return wantarray ? ('a','b','c') : 3; # not ok
  return CORE::wantarray ? ('a', 'b', 'c') : 3; # not ok
  return ('a','b','c');                 # ok
  return 3;                             # ok
  sub get_stuff {
    return wantarray ? @things : \@things;
  }
  my $stuff = Stuff-&gt;new(stuff =&gt; get_stuff()); # oops! function will return a list!
</pre> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>

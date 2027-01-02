---
title: "Perl::Critic::Policy::Community::EmptyReturn(3)"
name: "perl-critic-policy-community-emptyreturn"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-emptyreturn/"
description: "Perl::Critic::Policy::Community::EmptyReturn – Don't use return with no arguments"
---

<p>Perl::Critic::Policy::Community::EmptyReturn – Don't use return with no arguments</p> <h2>DESCRIPTION</h2>
<p>Context-sensitive functions, while one way to write functions that DWIM (Do What I Mean), tend to instead lead to unexpected behavior when the function is accidentally used in a different context, especially if the function's behavior changes significantly based on context. This also can lead to vulnerabilities when a function is intended to be used as a scalar, but is used in a list, such as a hash constructor or function parameter list. &quot;return&quot; with no arguments will return either &quot;undef&quot; or an empty list depending on context. Instead, return the appropriate value explicitly.</p>

<pre>  return;       # not ok
  return ();    # ok
  return undef; # ok
  sub get_stuff {
    return unless @things;
    return join(' ', @things);
  }
  my %stuff = (
    one =&gt; 1,
    two =&gt; get_stuff(), # oops! function returns empty list if @things is empty
    three =&gt; 3,
  );
</pre>
<p>Empty returns are permitted by this policy if the subroutine contains no explicit return values, indicating it is intended to be used in void context.</p> <h2>CAVEATS</h2>
<p>This policy currently only checks return statements in named subroutines, anonymous subroutines are not checked. Also, return statements within blocks, other than compound statements like &quot;if&quot; and &quot;foreach&quot;, are not considered when determining if a function is intended to be used in void context.</p>
<p>Any non-empty return will cause empty returns within the same subroutine to report violations, even though in list context, &quot;return&quot; and &quot;return ()&quot; are functionally equivalent. It is recommended to explicitly specify an empty list return with &quot;return ()&quot; in a function that intends to return list context.</p> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>

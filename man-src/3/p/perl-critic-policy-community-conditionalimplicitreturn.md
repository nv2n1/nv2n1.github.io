---
title: "Perl::Critic::Policy::Community::ConditionalImplicitReturn(3)"
name: "perl-critic-policy-community-conditionalimplicitreturn"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-conditionalimplicitreturn/"
description: "Perl::Critic::Policy::Community::ConditionalImplicitReturn – Don't end a subroutine with a conditional block"
---

<p>Perl::Critic::Policy::Community::ConditionalImplicitReturn – Don't end a subroutine with a conditional block</p> <h2>DESCRIPTION</h2>
<p>If the last statement in a subroutine is a conditional block such as &quot;if ($foo) { ... }&quot;, and the &quot;else&quot; condition is not handled, the subroutine will return an unexpected value when the condition fails, and it is most likely a logic error. Specify a return value after the conditional, or handle the &quot;else&quot; condition.</p>

<pre>  sub { ... if ($foo) { return 1 } }                   # not ok
  sub { ... if ($foo) { return 1 } return 0 }          # ok
  sub { ... if ($foo) { return 1 } else { return 0 } } # ok
</pre>
<p>This policy only applies if the subroutine contains a return statement with an explicit return value, indicating it is not intended to be used in void context.</p> <h2>CAVEATS</h2>
<p>This policy currently only checks for implicitly returned conditionals in named subroutines, anonymous subroutines are not checked. Also, return statements within blocks, other than compound statements like &quot;if&quot; and &quot;foreach&quot;, are not considered when determining if a function is intended to be used in void context.</p> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>

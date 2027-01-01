---
title: "Perl::Critic::Policy::Subroutines::ProhibitManyArgs(3)"
name: "perl-critic-policy-subroutines-prohibitmanyargs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-subroutines-prohibitmanyargs/"
description: "Perl::Critic::Policy::Subroutines::ProhibitManyArgs – Too many arguments."
---

<p>Perl::Critic::Policy::Subroutines::ProhibitManyArgs – Too many arguments.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Subroutines that expect large numbers of arguments are hard to use because programmers routinely have to look at documentation to remember the order of those arguments. Many arguments is often a sign that a subroutine should be refactored or that an object should be passed to the routine.</p> <h2>CONFIGURATION</h2>
<p>By default, this policy allows up to 5 arguments without warning. To change this threshold, put entries in a <i>.perlcriticrc</i> file like this:</p>

<pre>  [Subroutines::ProhibitManyArgs]
  max_arguments = 6
</pre>
<p>To ignore $self or $class in your argument count, as long as they're the first argument, use:</p>

<pre>  [Subroutines::ProhibitManyArgs]
  skip_object = 1
</pre> <h2>CAVEATS</h2>
<p>PPI doesn't currently detect anonymous subroutines, so we don't check those. This should just work when PPI gains that feature.</p>
<p>We don't check for @ARG, the alias for @_ from English.pm. That's deprecated anyway.</p> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2023 Chris Dolan. Many rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>

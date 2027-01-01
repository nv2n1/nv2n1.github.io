---
title: "Perl::Critic::Policy::Subroutines::ProhibitNestedSubs(3)"
name: "perl-critic-policy-subroutines-prohibitnestedsubs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-subroutines-prohibitnestedsubs/"
description: "Perl::Critic::Policy::Subroutines::ProhibitNestedSubs – \"sub never { sub correct {} }\"."
---

<p>Perl::Critic::Policy::Subroutines::ProhibitNestedSubs – &quot;sub never { sub correct {} }&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p><b>Attention would-be clever Perl writers (including Younger RJBS):</b></p>
<p>This does not do what you think:</p>

<pre>  sub do_something {
      ...
      sub do_subprocess {
          ...
      }
      ...
  }
</pre>
<p>do_subprocess() is global, despite where it is declared. Either write your subs without nesting or use anonymous code references.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>NOTE</h2>
<p>Originally part of Perl::Critic::Tics.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;rjbs@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Ricardo SIGNES.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

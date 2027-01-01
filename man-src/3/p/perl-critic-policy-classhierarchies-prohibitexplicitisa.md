---
title: "Perl::Critic::Policy::ClassHierarchies::ProhibitExplicitISA(3)"
name: "perl-critic-policy-classhierarchies-prohibitexplicitisa"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-classhierarchies-prohibitexplicitisa/"
description: "Perl::Critic::Policy::ClassHierarchies::ProhibitExplicitISA – Employ \"use parent\" instead of \"@ISA\"."
---

<p>Perl::Critic::Policy::ClassHierarchies::ProhibitExplicitISA – Employ &quot;use parent&quot; instead of &quot;@ISA&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway recommends employing &quot;use parent qw(Foo)&quot; instead of the usual &quot;our @ISA = qw(Foo)&quot; because the former happens at compile time and the latter at runtime. The parent pragma also automatically loads &quot;Foo&quot; for you so you save a line of easily-forgotten code.</p>
<p>The original version of this policy recommended base instead of parent, which is now obsolete.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2022 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

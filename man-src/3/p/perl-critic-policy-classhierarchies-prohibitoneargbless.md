---
title: "Perl::Critic::Policy::ClassHierarchies::ProhibitOneArgBless(3)"
name: "perl-critic-policy-classhierarchies-prohibitoneargbless"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-classhierarchies-prohibitoneargbless/"
description: "Perl::Critic::Policy::ClassHierarchies::ProhibitOneArgBless – Write \"bless {}, $class;\" instead of just \"bless {};\"."
---

<p>Perl::Critic::Policy::ClassHierarchies::ProhibitOneArgBless – Write &quot;bless {}, $class;&quot; instead of just &quot;bless {};&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Always use the two-argument form of &quot;bless&quot; because it allows subclasses to inherit your constructor.</p>

<pre>    sub new {
        my $class = shift;
        my $self = bless {};          # not ok
        my $self = bless {}, $class;  # ok
        return $self;
    }
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

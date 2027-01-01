---
title: "Perl::Critic::Policy::ClassHierarchies::ProhibitAutoloading(3)"
name: "perl-critic-policy-classhierarchies-prohibitautoloading"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-classhierarchies-prohibitautoloading/"
description: "Perl::Critic::Policy::ClassHierarchies::ProhibitAutoloading – AUTOLOAD methods should be avoided."
---

<p>Perl::Critic::Policy::ClassHierarchies::ProhibitAutoloading – AUTOLOAD methods should be avoided.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Declaring a subroutine with the name &quot;AUTOLOAD&quot; will violate this Policy. The &quot;AUTOLOAD&quot; mechanism is an easy way to generate methods for your classes, but unless they are carefully written, those classes are difficult to inherit from. And over time, the &quot;AUTOLOAD&quot; method will become more and more complex as it becomes responsible for dispatching more and more functions. You're better off writing explicit accessor methods. Editor macros can help make this a little easier.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

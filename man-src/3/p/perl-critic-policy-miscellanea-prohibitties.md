---
title: "Perl::Critic::Policy::Miscellanea::ProhibitTies(3)"
name: "perl-critic-policy-miscellanea-prohibitties"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-miscellanea-prohibitties/"
description: "Perl::Critic::Policy::Miscellanea::ProhibitTies – Do not use \"tie\"."
---

<p>Perl::Critic::Policy::Miscellanea::ProhibitTies – Do not use &quot;tie&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway discourages using &quot;tie&quot; to bind Perl primitive variables to user-defined objects. Unless the tie is done close to where the object is used, other developers probably won't know that the variable has special behavior. If you want to encapsulate complex behavior, just use a proper object or subroutine.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>

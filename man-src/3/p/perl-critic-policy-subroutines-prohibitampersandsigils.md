---
title: "Perl::Critic::Policy::Subroutines::ProhibitAmpersandSigils(3)"
name: "perl-critic-policy-subroutines-prohibitampersandsigils"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-subroutines-prohibitampersandsigils/"
description: "Perl::Critic::Policy::Subroutines::ProhibitAmpersandSigils – Don't call functions with a leading ampersand sigil."
---

<p>Perl::Critic::Policy::Subroutines::ProhibitAmpersandSigils – Don't call functions with a leading ampersand sigil.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Since Perl 5, the ampersand sigil is completely optional when invoking subroutines. It also turns off checking of subroutine prototypes. It's easily confused with the bitwise 'and' operator.</p>

<pre>  @result = &amp;some_function(); # not ok
  @result = some_function();  # ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>

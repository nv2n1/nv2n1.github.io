---
title: "Perl::Critic::Policy::Variables::ProtectPrivateVars(3)"
name: "perl-critic-policy-variables-protectprivatevars"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-variables-protectprivatevars/"
description: "Perl::Critic::Policy::Variables::ProtectPrivateVars – Prevent access to private vars in other packages."
---

<p>Perl::Critic::Policy::Variables::ProtectPrivateVars – Prevent access to private vars in other packages.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>By convention Perl authors (like authors in many other languages) indicate private methods and variables by inserting a leading underscore before the identifier. This policy catches attempts to access private variables from outside the package itself.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>HISTORY</h2>
<p>This policy is inspired by a similar test in B::Lint</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::Subroutines::ProtectPrivateSubs</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2011 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>

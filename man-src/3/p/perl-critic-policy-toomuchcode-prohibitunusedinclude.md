---
title: "Perl::Critic::Policy::TooMuchCode::ProhibitUnusedInclude(3)"
name: "perl-critic-policy-toomuchcode-prohibitunusedinclude"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-toomuchcode-prohibitunusedinclude/"
description: "TooMuchCode::ProhibitUnusedInclude – Find unused include statements."
---

<p>TooMuchCode::ProhibitUnusedInclude -- Find unused include statements.</p> <h2>DESCRIPTION</h2>
<p>This critic policy scans for unused include statement according to their documentation.</p>
<p>For example, Try::Tiny implicitly introduce a &quot;try&quot; subroutine that takes a block. Therefore, a lonely &quot;use Try::Tiny&quot; statement without a &quot;try { .. }&quot; block somewhere in its scope is considered to be an &quot;Unused Include&quot;.</p>
<p>Notice: This module use a hard-coded list of commonly-used CPAN modules with symbols exported from them. Although it is relatively static, it needs to be revised from time to time.</p>

---
title: "Perl::Critic::Policy::TooMuchCode::ProhibitDuplicateSub(3)"
name: "perl-critic-policy-toomuchcode-prohibitduplicatesub"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-toomuchcode-prohibitduplicatesub/"
description: "TooMuchCode::ProhibitDuplicateSub – When 2 subroutines are defined with the same name, report the first one."
---

<p>TooMuchCode::ProhibitDuplicateSub – When 2 subroutines are defined with the same name, report the first one.</p> <h2>DESCRIPTION</h2>
<p>This policy checks if there are subroutine definitions with identical names under the same namespace. If they exists, all but the last one are marked as violation.</p>
<p>perl runtime allows a named subroutine to be redefined in the same source file and the latest definition wins. In the event that this is done by developers, preferably unintentionally, perl runtime warns about a subroutine is redefined with the position is for the one that wins. This policy does the opposite.</p>
<p>Although the last one is not marked as a violation, it's position is reported together. Making it easier for developer to locate the subroutine.</p>
<p>Should the developer decide to programmatically remove the duplicates, simply go through all the violations and remove those statements.</p>

---
title: "Perl::Critic::Policy::InputOutput::ProhibitInteractiveTest(3)"
name: "perl-critic-policy-inputoutput-prohibitinteractivetest"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-inputoutput-prohibitinteractivetest/"
description: "Perl::Critic::Policy::InputOutput::ProhibitInteractiveTest – Use prompt() instead of -t."
---

<p>Perl::Critic::Policy::InputOutput::ProhibitInteractiveTest – Use prompt() instead of -t.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>The &quot;-t&quot; operator is fragile and complicated. When you are testing whether &quot;STDIN&quot; is interactive, It's much more robust to use well-tested CPAN modules like IO::Interactive.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2011 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

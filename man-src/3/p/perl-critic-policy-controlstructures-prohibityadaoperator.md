---
title: "Perl::Critic::Policy::ControlStructures::ProhibitYadaOperator(3)"
name: "perl-critic-policy-controlstructures-prohibityadaoperator"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-controlstructures-prohibityadaoperator/"
description: "Perl::Critic::Policy::ControlStructures::ProhibitYadaOperator – Never use \"...\" in production code."
---

<p>Perl::Critic::Policy::ControlStructures::ProhibitYadaOperator – Never use &quot;...&quot; in production code.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>The yada operator &quot;...&quot; is not something you'd want in production code because it will throw an exception when executed. However, it is perfectly useful in less critical environments as a placeholder for code not yet implemented.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Alan Berndt &lt;alan@eatabrick.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2015-2017 Alan Berndt. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>

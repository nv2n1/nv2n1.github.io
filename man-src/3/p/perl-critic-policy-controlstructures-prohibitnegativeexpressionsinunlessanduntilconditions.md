---
title: "Perl::Critic::Policy::ControlStructures::ProhibitNegativeExpressionsInUnlessAndUntilConditions(3)"
name: "perl-critic-policy-controlstructures-prohibitnegativeexpressionsinunlessanduntilconditions"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-controlstructures-prohibitnegativeexpressionsinunlessanduntilconditions/"
description: "Perl::Critic::Policy::ControlStructures::ProhibitNegativeExpressionsInUnlessAndUntilConditions – Don't use operators like \"not\", \"!~\", and \"le\" within \"until\" and \"unless\"."
---

<p>Perl::Critic::Policy::ControlStructures::ProhibitNegativeExpressionsInUnlessAndUntilConditions – Don't use operators like &quot;not&quot;, &quot;!~&quot;, and &quot;le&quot; within &quot;until&quot; and &quot;unless&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<pre>    until ($foo ne 'blah') {          #not ok
        ...
    }
    while ($foo eq 'blah') {          #ok
        ...
    }
</pre>
<p>A number of people have problems figuring out the meaning of doubly negated expressions. &quot;unless&quot; and &quot;until&quot; are both negative constructs, so any negative (e.g. &quot;!~&quot;) or reversible operators (e.g. &quot;le&quot;) included in their conditional expressions are double negations. Conway considers the following operators to be difficult to understand within &quot;unless&quot; and &quot;until&quot;:</p>

<pre>  ! not
  !~ ne !=
  &lt;   &gt;   &lt;=  &gt;=  &lt;=&gt;
  lt  gt  le  ge  cmp
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::ControlStructures::ProhibitUnlessBlocks</p> <h2>AUTHOR</h2>
<p>Elliot Shank &quot;&lt;perl@galumph.com&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2023 Elliot Shank</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>

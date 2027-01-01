---
title: "Perl::Critic::Policy::Subroutines::ProhibitExcessComplexity(3)"
name: "perl-critic-policy-subroutines-prohibitexcesscomplexity"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-subroutines-prohibitexcesscomplexity/"
description: "Perl::Critic::Policy::Subroutines::ProhibitExcessComplexity – Minimize complexity by factoring code into smaller subroutines."
---

<p>Perl::Critic::Policy::Subroutines::ProhibitExcessComplexity – Minimize complexity by factoring code into smaller subroutines.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>All else being equal, complicated code is more error-prone and more expensive to maintain than simpler code. The first step towards managing complexity is to establish formal complexity metrics. One such metric is the McCabe score, which describes the number of possible paths through a subroutine. This Policy approximates the McCabe score by summing the number of conditional statements and operators within a subroutine. Research has shown that a McCabe score higher than 20 is a sign of high-risk, potentially untestable code. See &lt;http://en.wikipedia.org/wiki/Cyclomatic_complexity&gt; for some discussion about the McCabe number and other complexity metrics.</p>
<p>The usual prescription for reducing complexity is to refactor code into smaller subroutines. Mark Dominus book &quot;Higher Order Perl&quot; also describes callbacks, recursion, memoization, iterators, and other techniques that help create simple and extensible Perl code.</p> <h2>CONFIGURATION</h2>
<p>The maximum acceptable McCabe can be set with the &quot;max_mccabe&quot; configuration item. Any subroutine with a McCabe score higher than this number will generate a policy violation. The default is 20. An example section for a <i>.perlcriticrc</i>:</p>

<pre>  [Subroutines::ProhibitExcessComplexity]
  max_mccabe = 30
</pre> <h2>NOTES</h2>
<pre>  &quot;Everything should be made as simple as possible, but no simpler.&quot;
                                                  -- Albert Einstein
</pre>
<p>Complexity is subjective, but formal complexity metrics are still incredibly valuable. Every problem has an inherent level of complexity, so it is not necessarily optimal to minimize the McCabe number. So don't get offended if your code triggers this Policy. Just consider if there <b>might</b> be a simpler way to get the job done.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>

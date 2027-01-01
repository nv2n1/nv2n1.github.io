---
title: "Perl::Critic::Policy::TestingAndDebugging::RequireTestLabels(3)"
name: "perl-critic-policy-testinganddebugging-requiretestlabels"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-testinganddebugging-requiretestlabels/"
description: "Perl::Critic::Policy::TestingAndDebugging::RequireTestLabels – Tests should all have labels."
---

<p>Perl::Critic::Policy::TestingAndDebugging::RequireTestLabels – Tests should all have labels.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Most Perl modules with regression tests use Test::More as infrastructure for writing and running those tests. It has an easy, procedural syntax for writing comparisons of results to expectations.</p>
<p>Most of the Test::More functions allow the programmer to add an optional label that describes what each test is trying to judge. When a test goes wrong, these labels are very useful for quickly determining where the problem originated.</p>
<p>This policy enforces that all Test::More functions have labels where applicable. This only applies to code that has a &quot;use Test::More&quot; or &quot;require Test::More&quot; declaration (see below to add more test modules to the list).</p> <h2>CONFIGURATION</h2>
<p>A list of additional modules to require label parameters be passed to their methods can be specified with the &quot;modules&quot; option. The list must consist of whitespace-delimited, fully-qualified module names. For example:</p>

<pre>    [TestingAndDebugging::RequireTestLabels]
    modules = My::Test::SubClass  Some::Other::Module
</pre>
<p>The module list always implicitly includes Test::More.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2021 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

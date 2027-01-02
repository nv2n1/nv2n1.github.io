---
title: "Test::BDD::Cucumber(3)"
name: "test-bdd-cucumber"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber/"
description: "Test::BDD::Cucumber – Feature-complete Cucumber-style testing in Perl"
---

<p>Test::BDD::Cucumber – Feature-complete Cucumber-style testing in Perl</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>SYNOPSIS</h2>
<pre><code>   # Driving tests using the 'pherkin' binary that comes with the distribution
   $ pherkin -l -b t/
   # Or choose a subset of tests to be run by selecting all scenarios tagged 'slow'
   $ pherkin -l -b --tags @slow t/
   # Or all those /not/ tagged 'slow'
   $ pherkin -l -b --tags ~@slow
   # Fail on missing steps (by default prints as orange output and succeeds tests)
   $ pherkin -l -b --strict t/
   # Driving tests using 'prove' integration
   $ prove --source Feature --ext=.feature examples/
   # Driving parallel tests using 'prove'
   $ prove -r --source Feature -j 9 --ext=.feature t/</code></pre><h2>DESCRIPTION</h2>
<p>Cucumber for Perl, integrated with Test2, Test::More and prove.</p>
<p>The implementation supports the following Gherkin keywords in feature files: &quot;Feature&quot;, &quot;Scenario&quot;, &quot;Scenario Outline&quot;, &quot;Examples&quot;, &quot;Given&quot;, &quot;When&quot;, &quot;Then&quot;, &quot;And&quot; and &quot;But&quot;. Additionally, &quot;Scenario&quot; can be used as a synonym for &quot;Scenario Outline&quot; (with &quot;Examples&quot;). This best maps to Gherkin version 6.0.13 &lt;https://github.com/cucumber/cucumber/blob/master/gherkin/CHANGELOG.md#6013---2018-09-25&gt;, but without support for its new &quot;Rule&quot; and &quot;Example&quot; keywords.</p>
<p>This implementation supports the same languages as Gherkin 15.0.0 - that is, it supports exactly the same translated keywords.</p>
<p>Behaviour of this module is similar to that, but sometimes different from the <i>real</i> Cucumber, the plan is to move use the same parser and behaviour.</p> <h2>GETTING STARTED</h2>
<p>This module comes with a few introductory tutorials.</p>
<ul> <li>A Cucumber feature writing tutorial <p>for those new to Cucumber and BDD testing</p> </li> <li>A Step writing tutorial <p>to get you started writing the code run for each &quot;Given&quot;, &quot;Then&quot;, &quot;When&quot; step</p> </li> <li>A guide on integrating with your test suite</li> <li>An architecture overview <p>for those who want to extend or hook into feature file execution</p> </li> <li>Documentation of the command-line tool App::pherkin</li>
</ul> <h2>BUGS AND LIMITATIONS</h2>
<p>For current bugs, check the issue tracer at GitHub: &lt;https://github.com/pherkin/test-bdd-cucumber-perl/issues&gt;</p>
<p>One thing need specific mentioning:</p>
<dl> 
<dt>•</dt> 
<dd>Due to the use of its own parser, differences probably exist in the interpretation of feature files when comparing to Cucumber. <p>Also see the issue &lt;https://github.com/pherkin/test-bdd-cucumber-perl/issues/73&gt; for tracking this topic.</p> </dd>
</dl> <h2>PROJECT RESOURCES</h2>
<ul> <li>Source code repository at &lt;https://github.com/pherkin/test-bdd-cucumber-perl&gt;</li> <li>Bug tracker at &lt;https://github.com/pherkin/test-bdd-cucumber-perl/issues&gt;</li> <li>Mailing list at &lt;mailto:perl-pherkin@googlegroups.com&gt;</li> <li>Chat (Gitter) at &lt;https://gitter.im/pjlsergeant/test-bdd-cucumber-perl&gt;</li> <li>Chat (IRC) at &lt;irc://irc.freenode.net/#perl&gt;</li> <li>Website at &lt;https://pherkin.pm&gt;</li>
</ul> <h2>SEE ALSO</h2>
<p>Gherkin - A Gherkin parser and compiler</p> <h2>AUTHORS</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p>
<p>Erik Huelsmann &quot;ehuels@gmail.com&quot;</p>
<p>Ben Rodgers &quot;ben@bdr.org&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>

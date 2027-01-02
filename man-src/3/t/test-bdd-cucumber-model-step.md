---
title: "Test::BDD::Cucumber::Model::Step(3)"
name: "test-bdd-cucumber-model-step"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-model-step/"
description: "Test::BDD::Cucumber::Model::Step – Model to represent a step in a scenario"
---

<p>Test::BDD::Cucumber::Model::Step – Model to represent a step in a scenario</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>Model to represent a step in a scenario</p> <h2>ATTRIBUTES</h2> <h3>text</h3>
<p>The text of the step, once Scenario Outlines have been applied</p> <h3>verb</h3> <h3>verb_original</h3>
<p>The verb used for the step ('Given'/'When'/etc). &quot;verb_original&quot; is the one that appeared in the physical file - this will sometimes be &quot;and&quot;.</p> <h3>line</h3>
<p>The corresponding &lt;Test:BDD::Cucumber::Model::Line&gt;</p> <h3>data</h3>
<p>Step-related data. Either a string in the case of &quot;&quot;&quot; or an arrayref of hashrefs for a data table.</p> <h3>data_as_strings</h3>
<p>An arrayref of strings containing the original step's data, for printing out by harnesses</p> <h3>columns</h3>
<p>If data was in a table format, then the column names will be here in the order they appeared.</p> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>

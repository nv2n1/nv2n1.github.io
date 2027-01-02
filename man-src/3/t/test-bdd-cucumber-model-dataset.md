---
title: "Test::BDD::Cucumber::Model::Dataset(3)"
name: "test-bdd-cucumber-model-dataset"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-model-dataset/"
description: "Test::BDD::Cucumber::Model::Scenario – Model to represent a scenario"
---

<p>Test::BDD::Cucumber::Model::Scenario – Model to represent a scenario</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>Model to represent a scenario</p> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>The text after the &quot;Examples:&quot; keyword</p> <h3>description</h3>
<p>The text between the Scenario line and the first step line</p> <h3>data</h3>
<p>Scenario-related data table, as an arrayref of hashrefs</p> <h3>line</h3>
<p>A Test::BDD::Cucumber::Model::Line object corresponding to the line where the &quot;Scenario&quot; keyword is.</p> <h3>tags</h3>
<p>Tags that the scenario has been tagged with, and has inherited from its feature.</p> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>

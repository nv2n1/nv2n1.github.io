---
title: "Test::BDD::Cucumber::Model::Feature(3)"
name: "test-bdd-cucumber-model-feature"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-model-feature/"
description: "Test::BDD::Cucumber::Model::Feature – Model to represent a feature file, parsed"
---

<p>Test::BDD::Cucumber::Model::Feature – Model to represent a feature file, parsed</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>Model to represent a feature file, parsed</p> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>The text after the &quot;Feature:&quot; keyword</p> <h3>name_line</h3>
<p>A Test::BDD::Cucumber::Model::Line object corresponding to the line the &quot;Feature&quot; keyword was found on</p> <h3>satisfaction</h3>
<p>An arrayref of strings of the Conditions of Satisfaction</p> <h3>document</h3>
<p>The corresponding Test::BDD::Cucumber::Model::Document object</p> <h3>background</h3>
<p>The Test::BDD::Cucumber::Model::Scenario object that was marked as the background section.</p> <h3>keyword_original</h3>
<p>The keyword used in the input file; equivalent to specification keyword &quot;Feature&quot;.</p> <h3>scenarios</h3>
<p>An arrayref of the Test::BDD::Cucumber::Model::Scenario objects that constitute the test.</p> <h3>tags</h3>
<p>Tags that the feature has been tagged with, and will pass on to its Scenarios.</p> <h3>language</h3>
<p>Language the feature is written in. Defaults to 'en'.</p> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>

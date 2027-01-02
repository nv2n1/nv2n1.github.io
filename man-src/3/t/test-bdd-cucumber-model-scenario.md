---
title: "Test::BDD::Cucumber::Model::Scenario(3)"
name: "test-bdd-cucumber-model-scenario"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-model-scenario/"
description: "Test::BDD::Cucumber::Model::Scenario – Model to represent a scenario"
---

<p>Test::BDD::Cucumber::Model::Scenario – Model to represent a scenario</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>Model to represent a scenario</p> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>The text after the &quot;Scenario:&quot; keyword</p> <h3>description</h3>
<p>The text between the Scenario line and the first step line</p> <h3>steps</h3>
<p>The associated &lt;Test:BDD::Cucumber::Model::Step&gt; objects</p> <h3>datasets</h3>
<p>The dataset(s) associated with a scenario.</p> <h3>background</h3>
<p>Boolean flag to mark whether this was the background section</p> <h3>keyword</h3> <h3>keyword_original</h3>
<p>The keyword used in the input file (&quot;keyword_original&quot;) and its specification equivalent (&quot;keyword&quot;) used to start this scenario. (I.e. &quot;Background&quot;, &quot;Scenario&quot; and &quot;Scenario Outiline&quot;.)</p> <h3>line</h3>
<p>A Test::BDD::Cucumber::Model::Line object corresponding to the line where the &quot;Scenario&quot; keyword is.</p> <h3>tags</h3>
<p>Tags that the scenario has been tagged with, and has inherited from its feature.</p> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>

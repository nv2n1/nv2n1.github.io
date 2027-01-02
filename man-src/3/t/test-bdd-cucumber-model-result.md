---
title: "Test::BDD::Cucumber::Model::Result(3)"
name: "test-bdd-cucumber-model-result"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-model-result/"
description: "Test::BDD::Cucumber::Model::Result – Encapsulates a result state"
---

<p>Test::BDD::Cucumber::Model::Result – Encapsulates a result state</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>Encapsulation of result state - whether that's for a step, scenario, or feature</p> <h2>ATTRIBUTES</h2> <h3>result</h3>
<p>Enum of: &quot;passing&quot;, &quot;failing&quot;, &quot;pending&quot; or &quot;undefined&quot;. &quot;pending&quot; is used if there was any TODO output from a test, and &quot;undefined&quot; for a test that wasn't run, either due to no matching step, or because a previous step failed.</p> <h3>output</h3>
<p>The underlying test-output that contributed to a result.</p> <h2>METHODS</h2> <h3>from_children</h3>
<p>Collates the Result objects you pass in, and returns one that encompasses all of them.</p>
<p>As they may be varied, it runs through them in order of &quot;failing&quot;, &quot;undefined&quot;, &quot;pending&quot; and &quot;passing&quot; - the first it finds is the overall result. The empty set passes.</p>

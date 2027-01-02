---
title: "Test::BDD::Cucumber::Harness::Data(3)"
name: "test-bdd-cucumber-harness-data"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-harness-data/"
description: "Test::BDD::Cucumber::Harness::Data – Builds up an internal data representation of test passes / failures"
---

<p>Test::BDD::Cucumber::Harness::Data – Builds up an internal data representation of test passes / failures</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>A Test::BDD::Cucumber::Harness subclass which collates test data</p> <h2>ATTRIBUTES</h2> <h3>features</h3>
<p>An array-ref in which we store all the features executed, and completed. Until &quot;feature_done&quot; is called, it won't be in here.</p> <h3>current_feature</h3> <h3>current_scenario</h3> <h3>current_step</h3>
<p>The current feature/step/scenario for which we've had the starting method, but not the &quot;_done&quot; method.</p> <h3>feature</h3> <h3>feature_done</h3>
<p>Feature hashref looks like:</p>

<pre> {
        object    =&gt; Test::BDD::Cucumber::Model::Feature object
        scenarios =&gt; []
 }
</pre> <h3>scenario</h3> <h3>scenario_done</h3>
<p>Scenario hashref looks like:</p>

<pre> {
        object  =&gt; Test::BDD::Cucumber::Model::Scenario object
        dataset =&gt; Data hash the scenario was invoked with
        steps   =&gt; [],
 }
</pre> <h3>step</h3> <h3>step_done</h3>
<p>Step hashref looks like:</p>

<pre> {
        context =&gt; Test::BDD::Cucumber::StepContext object
        result  =&gt; Test::BDD::Cucumber::Model::Result object (after step_done)
 }
</pre> <h3>feature_status</h3> <h3>scenario_status</h3> <h3>step_status</h3>
<p>Accepting one of the data-hashes above, returns a Test::BDD::Cucumber::Model::Result object representing it. If it's a Feature or a Scenario, then it returns one representing all the child objects.</p> <h3>find_scenario_step_by_name</h3>
<p>Given a Scenario and a string, searches through the steps for it and returns the data-hash where the Step Object's &quot;&lt;-&quot;text&gt;&gt; matches the string.</p> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>

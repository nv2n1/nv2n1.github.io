---
title: "Test::BDD::Cucumber::Executor(3)"
name: "test-bdd-cucumber-executor"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-executor/"
description: "Test::BDD::Cucumber::Executor – Run through Feature and Harness objects"
---

<p>Test::BDD::Cucumber::Executor – Run through Feature and Harness objects</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>The Executor runs through Features, matching up the Step Lines with Step Definitions, and reporting on progress through the passed-in harness.</p> <h2>ATTRIBUTES</h2> <h3>matching</h3>
<p>The value of this attribute should be one of &quot;first&quot; (default), &quot;relaxed&quot; and &quot;strict&quot;.</p>
<p>By default (&quot;first&quot;), the first matching step is executed immediately, terminating the search for (further) matching steps. When &quot;matching&quot; is set to anything other than &quot;first&quot;, all steps are checked for matches. When set to &quot;relaxed&quot;, a warning will be generated on multiple matches. When set to &quot;strict&quot;, an exception will be thrown.</p> <h2>METHODS</h2> <h3>extensions</h3> <h3>add_extensions</h3>
<p>The attributes &quot;extensions&quot; is an arrayref of Test::BDD::Cucumber::Extension extensions. Extensions have their hook-functions called by the Executor at specific points in the BDD feature execution.</p>
<p><b>&quot;&lt;add_extensions&quot;</b><b></b> adds items in FIFO using <b>unshift()</b>&gt;, and are called in reverse order at the end hook; this means that if you:</p>

<pre>  add_extensions( 1 );
  add_extensions( 2, 3 );
</pre>
<p>The &quot;pre_*&quot; will be called in order 2, 3, 1, and &quot;post_*&quot; will be called in 1, 3, 2.</p> <h3>steps</h3> <h3>add_steps</h3>
<p>The attributes &quot;steps&quot; is a hashref of arrayrefs, storing steps by their Verb. add_steps() takes step definitions of the item list form:</p>

<pre> (
  [ Given =&gt; qr//, sub {} ],
 ),
</pre>
<p>Or, when metadata is specified with the step, of the form:</p>

<pre> (
  [ Given =&gt; qr//, { meta =&gt; $data }, sub {} ]
 ),
</pre>
<p>(where the hashref stores step metadata) and populates &quot;steps&quot; with them.</p> <h3>execute</h3>
<p>Execute accepts a feature object, a harness object, and an optional Cucumber::TagExpressions::ExpressionNode object and for each scenario in the feature which meets the tag requirements (or all of them, if you haven't specified one), runs &quot;execute_scenario&quot;.</p> <h3>execute_outline</h3>
<p>Accepts a hashref of options and executes each scenario definition in the scenario outline, or, lacking an outline, executes the single defined scenario.</p>
<p>Options:</p>
<p>&quot; feature &quot; - A Test::BDD::Cucumber::Model::Feature object</p>
<p>&quot; feature_stash &quot; - A hashref that should live the lifetime of <br/> feature execution</p>
<p>&quot; harness &quot; - A Test::BDD::Cucumber::Harness subclass object</p>
<p>&quot; outline &quot; - A Test::BDD::Cucumber::Model::Scenario object</p>
<p>&quot; background &quot; - An optional Test::BDD::Cucumber::Model::Scenario object representing the Background</p> <h3>execute_scenario</h3>
<p>Accepts a hashref of options, and executes each step in a scenario. Options:</p>
<p>&quot;feature&quot; - A Test::BDD::Cucumber::Model::Feature object</p>
<p>&quot;feature_stash&quot; - A hashref that should live the lifetime of feature execution</p>
<p>&quot;harness&quot; - A Test::BDD::Cucumber::Harness subclass object</p>
<p>&quot;scenario&quot; - A Test::BDD::Cucumber::Model::Scenario object</p>
<p>&quot;background_obj&quot; - An optional Test::BDD::Cucumber::Model::Scenario object representing the Background</p>
<p>&quot;scenario_stash&quot; - A hashref that lives the lifetime of the scenario execution</p>
<p>For each step, a Test::BDD::Cucumber::StepContext object is created, and passed to dispatch(). Nothing is returned - everything is played back through the Harness interface.</p> <h3>add_placeholders</h3>
<p>Accepts a text string and a hashref, and replaces &quot; &lt;placeholders&quot; &gt; with the values in the hashref, returning a string.</p> <h3>add_table_placeholders</h3>
<p>Accepts a hash with parsed table data and a hashref, and replaces &quot; &lt;placeholders&quot; &gt; with the values in the hashref, returning a copy of the parsed table hashref.</p> <h3>find_and_dispatch</h3>
<p>Accepts a Test::BDD::Cucumber::StepContext object, and searches through the steps that have been added to the executor object, executing against the first matching one (unless &quot;$self-&quot;matching&gt; indicates otherwise).</p>
<p>You can also pass in a boolean 'short-circuit' flag if the Scenario's remaining steps should be skipped, and a boolean flag to denote if it's a redispatched step.</p> <h3>dispatch($context, $stepdef, $short_circuit, $redispatch)</h3>
<p>Accepts a Test::BDD::Cucumber::StepContext object, and a reference to a step definition triplet (verb, metadata hashref, coderef) and executes it the coderef.</p>
<p>You can also pass in a boolean 'short-circuit' flag if the Scenario's remaining steps should be skipped.</p> <h3>skip_step</h3>
<p>Accepts a step-context, a result-type, and a textual reason, exercises the Harness's step start and step_done methods, and returns a skipped-test result.</p> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>

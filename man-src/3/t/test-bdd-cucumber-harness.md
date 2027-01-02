---
title: "Test::BDD::Cucumber::Harness(3)"
name: "test-bdd-cucumber-harness"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-harness/"
description: "Test::BDD::Cucumber::Harness – Base class for creating harnesses"
---

<p>Test::BDD::Cucumber::Harness – Base class for creating harnesses</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>Harnesses allow your feature files to be executed while telling the outside world about how the testing is going, and what's being tested. This is a base class for creating new harnesses. You can see Test::BDD::Cucumber::Harness::TermColor and Test::BDD::Cucumber::Harness::TAP for examples, although if you need to interact with the results in a more exciting way, you'd be best off interacting with Test::BDD::Cucumber::Harness::Data.</p> <h2>METHODS / EVENTS</h2> <h3>feature</h3> <h3>feature_done</h3>
<p>Called at the start and end of feature execution respectively. Both methods accept a single argument of a Test::BDD::Cucumber::Model::Feature.</p> <h3>background</h3> <h3>background_done</h3>
<p>If you have a background section, then we execute it as a quasi-scenario step before each scenario. These hooks are fired before and after that, and passed in the Test::BDD::Cucumber::Model::Scenario that represents the Background section, and a a dataset hash (although why would you use that?)</p> <h3>scenario</h3> <h3>scenario_done</h3>
<p>Called at the start and end of scenario execution respectively. Both methods accept a Test::BDD::Cucumber::Model::Scenario module and a dataset hash.</p> <h3>scenario_skip</h3>
<p>Called instead of &quot;scenario&quot; and &quot;scenario_done&quot; when a scenario is skipped. Although the only reason for skipping scenarios currently is being excluded due to tag expressions, this may change in the future.</p> <h3>step</h3> <h3>step_done</h3>
<p>Called at the start and end of step execution respectively. Both methods accept a Test::BDD::Cucumber::StepContext object. &quot;step_done&quot; also accepts a Test::BDD::Cucumber::Model::Result object and an arrayref of arrayrefs with locations of consolidated matches, for highlighting.</p>

<pre> [ [2,5], [7,9] ]
</pre> <h3>sub_step</h3> <h3>sub_step_done</h3>
<p>As per &quot;step&quot; and &quot;step_done&quot;, but for steps that have been called from other steps. None of the included harnesses respond to these methods, because generally the whole thing should be transparent, and the parent step handles passes, failures, etc.</p> <h3>startup</h3> <h3>shutdown</h3>
<p>Some tests will run one feature, some will run many. For this reason, you may have harnesses that have something they need to do on start (print an HTML header), that they shouldn't do at the start of every feature, or a close-down task (like running done_testing()), that again shouldn't happen on <i>every</i> feature close-out, just the last.</p>
<p>Just $self as the single argument for both.</p> <h3>add_result</h3>
<p>Called before &quot;step_done&quot; with the step's result. Expected to silently add the result in to a pool that facilitate the &quot;result&quot; method. No need to override this behaviour.</p> <h3>result</h3>
<p>Returns a collective view on the passing status of all steps run so far, as a Test::BDD::Cucumber::Model::Result object. Default implementation should be fine for all your needs.</p> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>

---
title: "Test::BDD::Cucumber::Manual::Architecture(3)"
name: "test-bdd-cucumber-manual-architecture"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-manual-architecture/"
description: "Test::BDD::Cucumber::Manual::Architecture – Structural Overview"
---

<p>Test::BDD::Cucumber::Manual::Architecture – Structural Overview</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>INTRODUCTION</h2>
<p>This short document exists to give you an idea how the different components of this distribution fit together. Components fall into three categories: one for dealing with definition of the step functions (Perl code), the other for dealing with feature files. And then there's the third group, with &quot;Test::BDD::Cucumber::Executor&quot; which links the two groups together; building on the steps to execute the features.</p>
<p>In the first group are &quot;Test::BDD::Cucumber::StepFile&quot; and &quot;Test::BDD::Cucumber::Loader&quot;. The second group is bigger and is comprised of</p>
<ul> <li>&quot;Test::BDD::Cucumber::Parser&quot;</li> <li>&quot;Test::BDD::Cucumber::Model::*&quot;</li>
</ul>
<p>The third group holds - next to &quot;Test::BDD::Cucumber::Executor&quot;:</p>
<ul> <li>&quot;Test::BDD::Cucumber::Harness::*&quot;</li> <li>&quot;Test::BDD::Cucumber::StepContext&quot;</li> <li>&quot;Test::BDD::Cucumber::Errors&quot;</li> <li>&quot;Test::BDD::Cucumber::Extension&quot;</li>
</ul>
<p>Please note that the &quot;Test::BDD::Cucumber::Harness&quot; should not be confused with &quot;TAP::Harness&quot; or &quot;Test2::Harness&quot;; this harness is TBC's own and optionally forwards events to the &quot;Test::Builder::Test&quot; harness.</p> <h2>MODELS</h2>
<p>The core of a Cucumber-based test suite are the feature files and the step definitions files. By convention, these are saved under &quot;/features/&quot; and &quot;/features/step_definitions/&quot; respectively.</p>
<p>The feature files are encapsulated by the classes in &quot;Test::BDD::Cucumber::Model&quot;.</p>

<pre>                  one to one
 TBCM::Feature&lt;-----------------&gt;TBCM::Document
      |                               |
      +-------------------+           |
      | has many          | has a     | has many
      V                   |           V
 TBCM::Scenario           +-----&gt;TBCM::Line
      |                            ^  ^
      +----------------------------+  |
      | has many                      |
      V                               |
 TBCM::Step---------------------------+
</pre> <h2>EXECUTOR</h2>
<p>We build up a Test::BDD::Cucumber::Executor object, in to which we load the step definitions. We then pass this in a Test::BDD::Cucumber::Model::Feature object, along with a Test::BDD::Cucumber::Harness object, which controls interaction with the outside world.</p> <h3>Test::Builder</h3>
<p>While running step functions, &quot;Test::BDD::Cucumber::Executor&quot; reroutes the flow of test events (calls to &quot;ok&quot;, &quot;fail&quot;, etc) to itself. Based on the collected data, the step itself is reported as a success or failure to the test driver.</p>
<p>Confusing about this situation is that both the channel to report through to the actual test driver is an instance of Test::Builder as well as the method used to route the stream of test events to itself uses a Test::Builder instance.</p> <h2>EXTENSION</h2>
<p>Extensions allow hooking into the execution of the steps, with pre- and post hooks for steps, scenarios, features and the entire execution. Extensions can provide additional step directories from which steps will be made available. The feature and scenario stashes are passed to the extension hooks allowing for a means of communication between the hooks and the steps.</p>
<p>Additionally, as of <i>0.60</i>, it's possible to define meta data for a step upon step definition like this example:</p>

<pre>  Given qr/a step with meta data/ =&gt; { meta =&gt; 'data' }, sub { };
</pre>
<p>This allows step function authors to communicate with extensions, because extensions receive this meta data in their &quot;pre_step&quot; callback:</p>

<pre>  sub pre_step {
    my ($stepdef, $step_context) = @_;
    my ($verb, $metadata, $stepfn) = @$stepdef;
    die 'All steps should have meta -&gt; data'
      unless $metadata-&gt;{meta} eq 'data';
  }
</pre>
<p>Extensions - when loaded by the pherkin test executor - receive their configuration from the pherkin.yaml configuration file, which works similar to the configuration of extensions in Behat &lt;http://docs.behat.org/en/v2.5/guides/7.config.html#extensions&gt;.</p>
<p>Note: when using extensions in combination with the &quot;TAP::Parser::SourceHandler::Feature&quot; plugin for &quot;prove&quot;, there is no guarantee that the &quot;pre_execute&quot; and &quot;post_execute&quot; hooks execute exactly once or even execute at all. This is a current limitation to be lifted in a future release.</p> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>

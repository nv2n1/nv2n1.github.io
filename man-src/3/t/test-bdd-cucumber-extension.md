---
title: "Test::BDD::Cucumber::Extension(3)"
name: "test-bdd-cucumber-extension"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-extension/"
description: "Test::BDD::Cucumber::Extension – Abstract superclass for extensions"
---

<p>Test::BDD::Cucumber::Extension – Abstract superclass for extensions</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>Provides an abstract superclass for extensions. Loaded extensions will have their hook-implementations triggered at specific points during the BDD script execution.</p> <h2>PROPERTIES</h2> <h3>config</h3>
<p>A hash, the configuration read from the config file, verbatim. Extensions should look for their own configuration in <br/> $self-&gt;config-&gt;{extensions}-&gt;{&lt;extension&gt;}</p> <h2>METHODS</h2> <h3><b>steps_directories()</b></h3>
<p>The returns an arrayref whose values enumerate directories (relative to the directory of the extension) which hold step files to be loaded when the extension is loaded.</p> <h3>pre_execute($app)</h3>
<p>Invoked by &quot;App::pherkin&quot; before executing any features. This callback allows generic extension setup. Reports errors by calling <b>croak()</b>. It is called once per &quot;App::pherkin&quot; instance.</p>
<p>Note that the &quot;TAP::Parser::SourceHandler::Feature&quot; plugin for &quot;prove&quot; might instantiate multiple &quot;App::pherkin&quot; objects, meaning it will create multiple instances of the extensions too. As such, this callback may be called once per instance, but multiple times in a Perl image.</p>
<p>The source handler &quot;fork&quot;s the running Perl instance in order to support the parallel testing &quot;-j&quot; option. This callback will be called pre-fork.</p> <h3><b>post_execute()</b></h3>
<p>Invoked by &quot;App::pherkin&quot; after executing all features. This callback allows generic extension teardown and cleanup. Reports errors by calling <b>croak()</b>.</p>
<p>Note: When the &quot;TAP::Parser::SourceHandler::Feature&quot; plugin for &quot;prove&quot; <br/> is used, there are no guarantees at this point that this hook is called <br/> only once.</p> <h3>pre_feature($feature, $feature_stash)</h3>
<p>Invoked by the Executor before executing the background and feature scenarios and their respective pre-hooks. Reports errors by calling <b>croak()</b>.</p> <h3>post_feature($feature, $feature_stash)</h3>
<p>Invoked by the Executor after executing the background and feature scenarios and their respective post-hooks. Reports errors by calling <b>croak()</b>.</p> <h3>pre_scenario($scenario, $feature_stash, $scenario_stash)</h3>
<p>Invoked by the Executor before executing the steps in $scenario and their respective pre-hooks. Reports errors by calling <b>croak()</b>.</p> <h3>post_scenario($scenario, $feature_stash, $scenario_stash, $failed)</h3>
<p>Invoked by the Executor after executing all the steps in $scenario and their respective post-hooks. Reports errors by calling <b>croak()</b>.</p>
<p>$failure indicates whether any of the steps in the scenario has failed.</p> <h3>pre_step($stepdef, $step_context)</h3>
<p>Invoked by the Executor before executing each step in $scenario. Reports errors by calling <b>croak()</b>.</p>
<p>$stepdef contains a reference to an array with step data:</p>

<pre>  [ qr//, { meta =&gt; $data }, $code ]
</pre>
<p>Feature and scenario stashes can be reached through</p>

<pre>  $step_context-&gt;stash-&gt;{feature}
  # and
  $step_context-&gt;stash-&gt;{scenario}
</pre>
<p>Feature, scenario and step (from the feature file) are available as</p>

<pre>  $step_context-&gt;feature
  $step_context-&gt;scenario
  $step_context-&gt;step
</pre>
<p>Note: <b>executed</b> steps, so not called for skipped steps.</p> <h3>post_step($stepdef, $step_context, $failed, $result)</h3>
<p>Invoked by the Executor after each executed step in $scenario. Reports errors by calling <b>croak()</b>.</p>
<p>$failed indicates that the step has not been completed successfully; this means the step can have failed, be marked as TODO or pending (not implemented).</p>
<p>$result is a &quot;Test::BDD::Cucumber::Model::Result&quot; instance which holds the completion status of the step.</p>
<p>Note: <b>executed</b> steps, so not called for skipped steps.</p> <h2>AUTHOR</h2>
<p>Erik Huelsmann &quot;ehuels@gmail.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2016-2023, Erik Huelsmann; Licensed under the same terms as Perl
</pre>

---
title: "Test::BDD::Cucumber::Manual::Integration(3)"
name: "test-bdd-cucumber-manual-integration"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-manual-integration/"
description: "Test::BDD::Cucumber::Manual::Integration – Test suite integration options"
---

<p>Test::BDD::Cucumber::Manual::Integration – Test suite integration options</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>How to use Test::BDD::Cucumber in your test suite</p> <h2>OVERVIEW</h2>
<p>Test::BDD::Cucumber offers two options to integrate your tests with your test framework:</p>

<pre> 1. Integration with C&lt;prove&gt; which will run your .feature
    files as it does .t files
 2. Creation of a .t file which fires off your selected .feature files
    (Test::Builder integration)
</pre>
<p>The benefits from using the former approach is that all &quot;prove&quot;'s advanced features like parallel testing, randomized order, &quot;--state&quot;ful runs, JUnit output, etc., are available out of the box.</p> <h2>prove integration</h2>
<p>With Test::BDD::Cucumber installed in the Perl search path (PERL5LIB) comes the possibility to run the .feature files with a &quot;prove&quot; command directly, by specifying</p>

<pre> $ prove -r
         --source Feature
         --ext=.feature
         --feature-option tags=~@wip
         t/
</pre>
<p>This command registers a &quot;prove&quot; plugin named &quot;Feature&quot; associated with the &quot;.feature&quot; extension. Additionally, it passes a tag filter to exclude @wip tagged features and scenarios from being run.</p>
<p>When executed, the command searches the &quot;t/&quot; directory recursively for files with the &quot;.feature&quot; extension. For each directory holding at least one &quot;.feature&quot; file, the step files are loaded from the &quot;step_definitions/&quot; subdirectory.</p>
<p>The command above will find and run <i>only</i> &quot;.feature&quot; files. When you want to run your regular &quot;.t&quot; files as well as Test::BDD::Cucumber's &quot;.feature&quot; files, run the following command:</p>

<pre> $ prove -r
         --source Perl
         --ext=.t
         --source Feature
         --ext=.feature
         --feature-option tags=~@wip
         t/
</pre> <h2>Test::Builder integration -- a documented example</h2>
<p>The code below needs to be stored in a &quot;.t&quot; file in the &quot;t/&quot; or &quot;xt/&quot; directory. When done that way, the tests are integrated into &quot;make test&quot; as generated from &quot;make test&quot; after &quot;perl Makefile.PL&quot;.</p>

<pre> #!perl
 use strict;
 use warnings;
 # This will find step definitions and feature files in the directory you point
 # it at below
 use Test::BDD::Cucumber::Loader;
 # This harness prints out nice TAP
 use Test::BDD::Cucumber::Harness::TAP;
 # Load a directory with Cucumber files in it. It will recursively execute any
 # file matching .*_steps.pl as a Step file, and .*\.feature as a feature file.
 # The features are returned in @features, and the executor is created with the
 # step definitions loaded.
 my ( $executor, @features ) = Test::BDD::Cucumber::Loader-&gt;load(
        't/cucumber_core_features/' );
 # Create a Harness to execute against. TAP harness prints TAP
 my $harness = Test::BDD::Cucumber::Harness::TAP-&gt;new({});
 # For each feature found, execute it, using the Harness to print results
 $executor-&gt;execute( $_, $harness ) for @features;
 # Shutdown gracefully
 $harness-&gt;shutdown();
</pre>

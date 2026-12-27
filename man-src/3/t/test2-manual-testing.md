---
title: "Test2::Manual::Testing(3)"
name: "test2-manual-testing"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-testing/"
description: "Test2::Manual::Testing – Hub for documentation about writing tests with Test2."
---

<p>Test2::Manual::Testing – Hub for documentation about writing tests with Test2.</p> <h2>DESCRIPTION</h2>
<p>This document outlines all the tutorials and POD that cover writing tests. This section does not cover any Test2 internals, nor does it cover how to write new tools, for that see Test2::Manual::Tooling.</p> <h2>NAMESPACE MAP</h2>
<p>When writing tests there are a couple namespaces to focus on:</p>
<dl> 
<dt>Test2::Tools::*</dt> 
<dd>This is where toolsets can be found. A toolset exports functions that help you make assertions about your code. Toolsets will only export functions, they should not ever have extra/global effects.</dd> 
<dt>Test2::Plugins::*</dt> 
<dd>This is where plugins live. Plugins should not export anything, but instead will introduce or alter behaviors for Test2 in general. These behaviors may be lexically scoped, or they may be global.</dd> 
<dt>Test2::Bundle::*</dt> 
<dd>Bundles combine toolsets and plugins together to reduce your boilerplate. First time test writers are encouraged to start with the Test2::V0 bundle (which is an exception to the namespace rule as it does not live under &quot;Test2::Bundle::&quot;). If you find yourself loading several plugins and toolsets over and over again you could benefit from writing your own bundle.</dd> 
<dt>Test2::Require::*</dt> 
<dd>This namespace contains modules that will cause a test to skip if specific conditions are not met. Use this if you have tests that only run on specific perl versions, or require external libraries that may not always be available.</dd>
</dl> <h2>LISTING DEPENDENCIES</h2>
<p>When you use Test2, specifically things included in Test2::Suite you need to list them in your modules test dependencies. It is important to note that you should list the tools/plugins/bundles you need, you should not simply list Test2::Suite as your dependency. Test2::Suite is a living distribution intended to represent the &quot;current&quot; best practices. As tools, plugins, and bundles evolve, old ones will become discouraged and potentially be moved from Test2::Suite into their own distributions.</p>
<p>One goal of Test2::Suite is to avoid breaking backwards compatibility. Another goal is to always improve by replacing bad designs with better ones. When necessary Test2::Suite will break old modules out into separate dists and define new ones, typically with a new bundle. In short, if we feel the need to break something we will do so by creating a new bundle, and discouraging the old one, but we will not break the old one.</p>
<p>So for example, if you use Test2::V0, and Dist::Zilla you should have this in your config:</p>

<pre>    [Prereqs / TestRequires]
    Test2::V0 = 0.000060
</pre>
<p>You <b>SHOULD NOT</b> do this:</p>

<pre>    [Prereqs / TestRequires]
    Test2::Suite = 0.000060
</pre>
<p>Because Test2::V0 might not always be part of Test2::Suite.</p>
<p>When writing new tests you should often check Test2::Suite to see what the current recommended bundle is.</p>
<p><i>Dist::Zilla</i></p>

<pre>    [Prereqs / TestRequires]
    Test2::V0 = 0.000060
</pre>
<p><i>ExtUtils::MakeMaker</i></p>

<pre>    my %WriteMakefileArgs = (
      ...,
      &quot;TEST_REQUIRES&quot; =&gt; {
        &quot;Test2::V0&quot; =&gt; &quot;0.000060&quot;
      },
      ...
    );
</pre>
<p><i>Module::Install</i></p>

<pre>    test_requires 'Test2::V0' =&gt; '0.000060';
</pre>
<p><i>Module::Build</i></p>

<pre>    my $build = Module::Build-&gt;new(
        ...,
        test_requires =&gt; {
            &quot;Test2::V0&quot; =&gt; &quot;0.000060&quot;,
        },
        ...
    );
</pre> <h2>TUTORIALS</h2> <h3>SIMPLE/INTRODUCTION TUTORIAL</h3>
<p>Test2::Manual::Testing::Introduction is an introduction to writing tests using the Test2 tools.</p> <h3>MIGRATING FROM TEST::BUILDER and TEST::MORE</h3>
<p>Test2::Manual::Testing::Migrating Is a tutorial for converting old tests that use Test::Builder or Test::More to the newer Test2 way of doing things.</p> <h3>ADVANCED PLANNING</h3>
<p>Test2::Manual::Testing::Planning is a tutorial on the many ways to set a plan.</p> <h3>TODO TESTS</h3>
<p>Test2::Manual::Testing::Todo is a tutorial for markings tests as TODO.</p> <h3>SUBTESTS</h3>
<p>COMING SOON.</p> <h3>COMPARISONS</h3>
<p>COMING SOON.</p>
<p><i>SIMPLE COMPARISONS</i></p>
<p>COMING SOON.</p>
<p><i>ADVANCED COMPARISONS</i></p>
<p>COMING SOON.</p> <h3>TESTING EXPORTERS</h3>
<p>COMING SOON.</p> <h3>TESTING CLASSES</h3>
<p>COMING SOON.</p> <h3>TRAPPING</h3>
<p>COMING SOON.</p>
<p><i>TRAPPING EXCEPTIONS</i></p>
<p>COMING SOON.</p>
<p><i>TRAPPING WARNINGS</i></p>
<p>COMING SOON.</p> <h3>DEFERRED TESTING</h3>
<p>COMING SOON.</p> <h3>MANAGING ENCODINGS</h3>
<p>COMING SOON.</p> <h3>AUTO-ABORT ON FAILURE</h3>
<p>COMING SOON.</p> <h3>CONTROLLING RANDOM BEHAVIOR</h3>
<p>COMING SOON.</p> <h3>WRITING YOUR OWN BUNDLE</h3>
<p>COMING SOON.</p> <h2>TOOLSET DOCUMENTATION</h2>
<p>COMING SOON.</p> <h2>PLUGIN DOCUMENTATION</h2>
<p>COMING SOON.</p> <h2>BUNDLE DOCUMENTATION</h2>
<p>COMING SOON.</p> <h2>REQUIRE DOCUMENTATION</h2>
<p>COMING SOON.</p> <h2>SEE ALSO</h2>
<p>Test2::Manual - Primary index of the manual.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2-Manual can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>

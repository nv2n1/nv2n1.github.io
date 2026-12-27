---
title: "Test2::Suite(3)"
name: "test2-suite"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-suite/"
description: "Test2::Suite – Distribution with a rich set of tools built upon the Test2 framework."
---

<p>Test2::Suite – Distribution with a rich set of tools built upon the Test2 framework.</p> <h2>DESCRIPTION</h2>
<p>Rich set of tools, plugins, bundles, etc built upon the Test2 testing library. If you are interested in writing tests, this is the distribution for you.</p> <h3>WHAT ARE TOOLS, PLUGINS, AND BUNDLES?</h3>
<dl> 
<dt>TOOLS</dt> 
<dd>Tools are packages that export functions for use in test files. These functions typically generate events. Tools <b>SHOULD NEVER</b> alter behavior of other tools, or the system in general.</dd> 
<dt>PLUGINS</dt> 
<dd>Plugins are packages that produce effects, or alter behavior of tools. An example would be a plugin that causes the test to bail out after the first failure. Plugins <b>SHOULD NOT</b> export anything.</dd> 
<dt>BUNDLES</dt> 
<dd>Bundles are collections of tools and plugins. A bundle should load and re-export functions from Tool packages. A bundle may also load and configure any number of plugins.</dd>
</dl>
<p>If you want to write something that both exports new functions, and affects behavior, you should write both a Tools distribution, and a Plugin distribution, then a Bundle that loads them both. This is important as it helps avoid the problem where a package exports much-desired tools, but also produces undesirable side-effects.</p> <h2>INCLUDED BUNDLES</h2>
<dl> 
<dt>Test2::V#</dt> 
<dd>These do not live in the bundle namespace as they are the primary ways to use Test2::Suite. <p>The current latest is Test2::V0.</p>  <pre>    use Test2::V0;
    # strict and warnings are on for you now.
    ok(...);
    # Note: is does deep checking, unlike the 'is' from Test::More.
    is(...);
    ...
    done_testing;
    </pre> <p>This bundle includes every tool listed in the &quot;INCLUDED TOOLS&quot; section below, except for Test2::Tools::ClassicCompare. This bundle provides most of what anyone writing tests could need. This is also the preferred bundle/toolset of the Test2 author.</p> <p>See Test2::V0 for complete documentation.</p> </dd> 
<dt>Extended</dt> 
<dd><b>** Deprecated **</b> See Test2::V0  <pre>    use Test2::Bundle::Extended;
    # strict and warnings are on for you now.
    ok(...);
    # Note: is does deep checking, unlike the 'is' from Test::More.
    is(...);
    ...
    done_testing;
    </pre> <p>This bundle includes every tool listed in the &quot;INCLUDED TOOLS&quot; section below, except for Test2::Tools::ClassicCompare. This bundle provides most of what anyone writing tests could need. This is also the preferred bundle/toolset of the Test2 author.</p> <p>See Test2::Bundle::Extended for complete documentation.</p> </dd> 
<dt>More</dt> 
<dd> <pre>    use Test2::Bundle::More;
    use strict;
    use warnings;
    plan 3; # Or you can use done_testing at the end
    ok(...);
    is(...); # Note: String compare
    is_deeply(...);
    ...
    done_testing; # Use instead of plan
    </pre> <p>This bundle is meant to be a <i>mostly</i> drop-in replacement for Test::More. There are some notable differences to be aware of however. Some exports are missing: &quot;eq_array&quot;, &quot;eq_hash&quot;, &quot;eq_set&quot;, $TODO, &quot;explain&quot;, &quot;use_ok&quot;, &quot;require_ok&quot;. As well it is no longer possible to set the plan at import: &quot;use .. tests =&gt; 5&quot;. $TODO has been replaced by the todo() function. Planning is done using &quot;plan&quot;, &quot;skip_all&quot;, or &quot;done_testing&quot;.</p> <p>See Test2::Bundle::More for complete documentation.</p> </dd> 
<dt>Simple</dt> 
<dd> <pre>    use Test2::Bundle::Simple;
    use strict;
    use warnings;
    plan 1;
    ok(...);
    </pre> <p>This bundle is meant to be a <i>mostly</i> drop-in replacement for Test::Simple. See Test2::Bundle::Simple for complete documentation.</p> </dd>
</dl> <h2>INCLUDED TOOLS</h2>
<dl> 
<dt>Basic</dt> 
<dd>Basic provides most of the essential tools previously found in Test::More. However it does not export any tools used for comparison. The basic &quot;pass&quot;, &quot;fail&quot;, &quot;ok&quot; functions are present, as are functions for planning. <p>See Test2::Tools::Basic for complete documentation.</p> </dd> 
<dt>Compare</dt> 
<dd>This provides &quot;is&quot;, &quot;like&quot;, &quot;isnt&quot;, &quot;unlike&quot;, and several additional helpers. <b>Note:</b> These are all <i>deep</i> comparison tools and work like a combination of Test::More's &quot;is&quot; and &quot;is_deeply&quot;. <p>See Test2::Tools::Compare for complete documentation.</p> </dd> 
<dt>ClassicCompare</dt> 
<dd>This provides Test::More flavored &quot;is&quot;, &quot;like&quot;, &quot;isnt&quot;, &quot;unlike&quot;, and &quot;is_deeply&quot;. It also provides &quot;cmp_ok&quot;. <p>See Test2::Tools::ClassicCompare for complete documentation.</p> </dd> 
<dt>Class</dt> 
<dd>This provides functions for testing objects and classes, things like &quot;isa_ok&quot;. <p>See Test2::Tools::Class for complete documentation.</p> </dd> 
<dt>Defer</dt> 
<dd>This provides functions for writing test functions in one place, but running them later. This is useful for testing things that run in an altered state. <p>See Test2::Tools::Defer for complete documentation.</p> </dd> 
<dt>Encoding</dt> 
<dd>This exports a single function that can be used to change the encoding of all your test output. <p>See Test2::Tools::Encoding for complete documentation.</p> </dd> 
<dt>Exports</dt> 
<dd>This provides tools for verifying exports. You can verify that functions have been imported, or that they have not been imported. <p>See Test2::Tools::Exports for complete documentation.</p> </dd> 
<dt>Mock</dt> 
<dd>This provides tools for mocking objects and classes. This is based largely on Mock::Quick, but several interface improvements have been added that cannot be added to Mock::Quick itself without breaking backwards compatibility. <p>See Test2::Tools::Mock for complete documentation.</p> </dd> 
<dt>Ref</dt> 
<dd>This exports tools for validating and comparing references. <p>See Test2::Tools::Ref for complete documentation.</p> </dd> 
<dt>Spec</dt> 
<dd>This is an RSPEC implementation with concurrency support. <p>See Test2::Tools::Spec for more details.</p> </dd> 
<dt>Subtest</dt> 
<dd>This exports tools for running subtests. <p>See Test2::Tools::Subtest for complete documentation.</p> </dd> 
<dt>Target</dt> 
<dd>This lets you load the package(s) you intend to test, and alias them into constants/package variables. <p>See Test2::Tools::Target for complete documentation.</p> </dd>
</dl> <h2>INCLUDED PLUGINS</h2>
<dl> 
<dt>BailOnFail</dt> 
<dd>The much requested &quot;bail-out on first failure&quot; plugin. When this plugin is loaded, any failure will cause the test to bail out immediately. <p>See Test2::Plugin::BailOnFail for complete documentation.</p> </dd> 
<dt>DieOnFail</dt> 
<dd>The much requested &quot;die on first failure&quot; plugin. When this plugin is loaded, any failure will cause the test to die immediately. <p>See Test2::Plugin::DieOnFail for complete documentation.</p> </dd> 
<dt>ExitSummary</dt> 
<dd>This plugin gives you statistics and diagnostics at the end of your test in the event of a failure. <p>See Test2::Plugin::ExitSummary for complete documentation.</p> </dd> 
<dt>SRand</dt> 
<dd>Use this to set the random seed to a specific seed, or to the current date. <p>See Test2::Plugin::SRand for complete documentation.</p> </dd> 
<dt>UTF8</dt> 
<dd>Turn on utf8 for your testing. This sets the current file to be utf8, it also sets STDERR, STDOUT, and your formatter to all output utf8. <p>See Test2::Plugin::UTF8 for complete documentation.</p> </dd>
</dl> <h2>INCLUDED REQUIREMENT CHECKERS</h2>
<dl> 
<dt>AuthorTesting</dt> 
<dd>Using this package will cause the test file to be skipped unless the AUTHOR_TESTING environment variable is set. <p>See Test2::Require::AuthorTesting for complete documentation.</p> </dd> 
<dt>EnvVar</dt> 
<dd>Using this package will cause the test file to be skipped unless a custom environment variable is set. <p>See Test2::Require::EnvVar for complete documentation.</p> </dd> 
<dt>Fork</dt> 
<dd>Using this package will cause the test file to be skipped unless the system is capable of forking (including emulated forking). <p>See Test2::Require::Fork for complete documentation.</p> </dd> 
<dt>RealFork</dt> 
<dd>Using this package will cause the test file to be skipped unless the system is capable of true forking. <p>See Test2::Require::RealFork for complete documentation.</p> </dd> 
<dt>Module</dt> 
<dd>Using this package will cause the test file to be skipped unless the specified module is installed (and optionally at a minimum version). <p>See Test2::Require::Module for complete documentation.</p> </dd> 
<dt>Perl</dt> 
<dd>Using this package will cause the test file to be skipped unless the specified minimum perl version is met. <p>See Test2::Require::Perl for complete documentation.</p> </dd> 
<dt>Threads</dt> 
<dd>Using this package will cause the test file to be skipped unless the system has threading enabled. <p><b>Note:</b> This will not turn threading on for you.</p> <p>See Test2::Require::Threads for complete documentation.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>See the Test2 documentation for a namespace map. Everything in this distribution uses Test2.</p>
<p>Test2::Manual is the Test2 Manual.</p> <h2>CONTACTING US</h2>
<p>Many Test2 developers and users lurk on &lt;irc://irc.perl.org/#perl&gt;. We also have a slack team that can be joined by anyone with an &quot;@cpan.org&quot; email address &lt;https://perl-test2.slack.com/&gt; If you do not have an &quot;@cpan.org&quot; email you can ask for a slack invite by emailing Chad Granum &lt;exodist@cpan.org&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>

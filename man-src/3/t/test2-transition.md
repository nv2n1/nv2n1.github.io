---
title: "Test2::Transition(3)"
name: "test2-transition"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-transition/"
description: "Test2::Transition – Transition notes when upgrading to Test2"
---

<p>Test2::Transition – Transition notes when upgrading to Test2</p> <h2>DESCRIPTION</h2>
<p>This is where gotchas and breakages related to the Test2 upgrade are documented. The upgrade causes Test::Builder to defer to Test2 under the hood. This transition is mostly transparent, but there are a few cases that can trip you up.</p> <h2>THINGS THAT BREAK</h2>
<p>This is the list of scenarios that break with the new internals.</p> <h3>Test::Builder1.5/2 conditionals</h3>
<p><i>The Problem</i></p>
<p>a few years back there were two attempts to upgrade/replace Test::Builder. Confusingly these were called Test::Builder2 and Test::Builder1.5, in that order. Many people put conditionals in their code to check the Test::Builder version number and adapt their code accordingly.</p>
<p>The Test::Builder2/1.5 projects both died out. Now the conditional code people added has become a mine field. A vast majority of modules broken by Test2 fall into this category.</p>
<p><i>The Fix</i></p>
<p>The fix is to remove all Test::Builder1.5/2 related code. Either use the legacy Test::Builder API, or use Test2 directly.</p> <h3>Replacing the Test::Builder singleton</h3>
<p><i>The Problem</i></p>
<p>Some test modules would replace the Test::Builder singleton instance with their own instance or subclass. This was usually done to intercept or modify results as they happened.</p>
<p>The Test::Builder singleton is now a simple compatibility wrapper around Test2. The Test::Builder singleton is no longer the central place for results. Many results bypass the Test::Builder singleton completely, which breaks and behavior intended when replacing the singleton.</p>
<p><i>The Fix</i></p>
<p>If you simply want to intercept all results instead of letting them go to TAP, you should look at the Test2::API docs and read about pushing a new hub onto the hub stack. Replacing the hub temporarily is now the correct way to intercept results.</p>
<p>If your goal is purely monitoring of events use the &quot;Test2::Hub-&gt;listen()&quot; method exported by Test::More to watch events as they are fired. If you wish to modify results before they go to TAP look at the &quot;Test2::Hub-&gt;filter()&quot; method.</p> <h3>Directly Accessing Hash Elements</h3>
<p><i>The Problem</i></p>
<p>Some modules look directly at hash keys on the Test::Builder singleton. The problem here is that the Test::Builder singleton no longer holds anything important.</p>
<p><i>The Fix</i></p>
<p>The fix is to use the API specified in Test2::API to look at or modify state as needed.</p> <h3>Subtest indentation</h3>
<p><i>The Problem</i></p>
<p>An early change, in fact the change that made Test2 an idea, was a change to the indentation of the subtest note. It was decided it would be more readable to outdent the subtest note instead of having it inline with the subtest:</p>

<pre>    # subtest foo
        ok 1 - blah
        1..1
    ok 1 - subtest foo
</pre>
<p>The old style indented the note:</p>

<pre>        # subtest foo
        ok 1 - blah
        1..1
    ok 1 - subtest foo
</pre>
<p>This breaks tests that do string comparison of TAP output.</p>
<p><i>The Fix</i></p>

<pre>    my $indent = $INC{'Test2/API.pm'} ? '' : '    ';
    is(
        $subtest_output,
        &quot;${indent}# subtest foo&quot;,
        &quot;Got subtest note&quot;
    );
</pre>
<p>Check if $INC{'Test2/API.pm'} is set, if it is then no indentation should be expected. If it is not set, then the old Test::Builder is in use, indentation should be expected.</p> <h2>DISTRIBUTIONS THAT BREAK OR NEED TO BE UPGRADED</h2>
<p>This is a list of cpan modules that have been known to have been broken by the upgrade at one point.</p> <h3>WORKS BUT TESTS WILL FAIL</h3>
<p>These modules still function correctly, but their test suites will not pass. If you already have these modules installed then you can continue to use them. If you are trying to install them after upgrading Test::Builder you will need to force installation, or bypass the broken tests.</p>
<dl> 
<dt>Test::DBIx::Class::Schema</dt> 
<dd>This module has a test that appears to work around a Test::Builder bug. The bug appears to have been fixed by Test2, which means the workaround causes a failure. This can be easily updated, but nobody has done so yet. <p>Known broken in versions: 1.0.9 and older</p> </dd> 
<dt>Device::Chip</dt> 
<dd>Tests break due to subtest indentation. <p>Known broken in version 0.07. Apparently works fine in 0.06 though. Patch has been submitted to fix the issue.</p> </dd>
</dl> <h3>UPGRADE SUGGESTED</h3>
<p>These are modules that did not break, but had broken test suites that have since been fixed.</p>
<dl> 
<dt>Test::Exception</dt> 
<dd>Old versions work fine, but have a minor test name behavior that breaks with Test2. Old versions will no longer install because of this. The latest version on CPAN will install just fine. Upgrading is not required, but is recommended. <p>Fixed in version: 0.43</p> </dd> 
<dt>Data::Peek</dt> 
<dd>Some tests depended on $! and $? being modified in subtle ways. A patch was applied to correct things that changed. <p>The module itself works fine, there is no need to upgrade.</p> <p>Fixed in version: 0.45</p> </dd> 
<dt>circular::require</dt> 
<dd>Some tests were fragile and required base.pm to be loaded at a late stage. Test2 was loading base.pm too early. The tests were updated to fix this. <p>The module itself never broke, you do not need to upgrade.</p> <p>Fixed in version: 0.12</p> </dd> 
<dt>Test::Module::Used</dt> 
<dd>A test worked around a now-fixed planning bug. There is no need to upgrade if you have an old version installed. New versions install fine if you want them. <p>Fixed in version: 0.2.5</p> </dd> 
<dt>Test::Moose::More</dt> 
<dd>Some tests were fragile, but have been fixed. The actual breakage was from the subtest comment indentation change. <p>No need to upgrade, old versions work fine. Only new versions will install.</p> <p>Fixed in version: 0.025</p> </dd> 
<dt>Test::FITesque</dt> 
<dd>This was broken by a bugfix to how planning is done. The test was updated after the bugfix. <p>Fixed in version: 0.04</p> </dd> 
<dt>Test::Kit</dt> 
<dd>Old versions work fine, but would not install because Test::Aggregate was in the dependency chain. An upgrade should not be needed. <p>Fixed in version: 2.15</p> </dd> 
<dt>autouse</dt> 
<dd>A test broke because it depended on Scalar::Util not being loaded. Test2 loads Scalar::Util. The test was updated to load Test2 after checking Scalar::Util's load status. <p>There is no need to upgrade if you already have it installed.</p> <p>Fixed in version: 1.11</p> </dd>
</dl> <h3>NEED TO UPGRADE</h3>
<dl> 
<dt>Test::SharedFork</dt> 
<dd>Old versions need to directly access Test::Builder singleton hash elements. The latest version on CPAN will still do this on old Test::Builder, but will defer to Test2::IPC on Test2. <p>Fixed in version: 0.35</p> </dd> 
<dt>Test::Builder::Clutch</dt> 
<dd>This works by doing overriding methods on the singleton, and directly accessing hash values on the singleton. A new version has been released that uses the Test2 API to accomplish the same result in a saner way. <p>Fixed in version: 0.07</p> </dd> 
<dt>Test::Dist::VersionSync</dt> 
<dd>This had Test::Builder2 conditionals. This was fixed by removing the conditionals. <p>Fixed in version: 1.1.4</p> </dd> 
<dt>Test::Modern</dt> 
<dd>This relied on &quot;Test::Builder-&gt;_try()&quot; which was a private method, documented as something nobody should use. This was fixed by using a different tool. <p>Fixed in version: 0.012</p> </dd> 
<dt>Test::UseAllModules</dt> 
<dd>Version 0.14 relied on &quot;Test::Builder-&gt;history&quot; which was available in Test::Builder 1.5. Versions 0.12 and 0.13 relied on other Test::Builder internals. <p>Fixed in version: 0.15</p> </dd> 
<dt>Test::More::Prefix</dt> 
<dd>Worked by applying a role that wrapped &quot;Test::Builder-&gt;_print_comment&quot;. Fixed by adding an event filter that modifies the message instead when running under Test2. <p>Fixed in version: 0.007</p> </dd>
</dl> <h3>STILL BROKEN</h3>
<dl> 
<dt>Test::Aggregate</dt> 
<dd>This distribution directly accesses the hash keys in the Test::Builder singleton. It also approaches the problem from the wrong angle, please consider using Test2::Aggregate for similar functionality and Test2::Harness which allows module preloading at the harness level. <p>Still broken as of version: 0.373</p> </dd> 
<dt>Test::Wrapper</dt> 
<dd>This module directly uses hash keys in the Test::Builder singleton. This module is also obsolete thanks to the benefits of Test2. Use intercept() from Test2::API to achieve a similar result. <p>Still broken as of version: 0.3.0</p> </dd> 
<dt>Test::ParallelSubtest</dt> 
<dd>This module overrides Test::Builder::subtest() and Test::Builder::done_testing(). It also directly accesses hash elements of the singleton. It has not yet been fixed. <p>Alternatives: Test2::AsyncSubtest and Test2::Workflow (not stable).</p> <p>Still broken as of version: 0.05</p> </dd> 
<dt>Test::Pretty</dt> 
<dd>See &lt;https://github.com/tokuhirom/Test-Pretty/issues/25&gt; <p>The author admits the module is crazy, and he is awaiting a stable release of something new (Test2) to completely rewrite it in a sane way.</p> <p>Still broken as of version: 0.32</p> </dd> 
<dt>Net::BitTorrent</dt> 
<dd>The tests for this module directly access Test::Builder hash keys. Most, if not all of these hash keys have public API methods that could be used instead to avoid the problem. <p>Still broken in version: 0.052</p> </dd> 
<dt>Test::Group</dt> 
<dd>It monkeypatches Test::Builder, and calls it &quot;black magic&quot; in the code. <p>Still broken as of version: 0.20</p> </dd> 
<dt>Test::Flatten</dt> 
<dd>This modifies the Test::Builder internals in many ways. A better was to accomplish the goal of this module is to write your own subtest function. <p>Still broken as of version: 0.11</p> </dd> 
<dt>Log::Dispatch::Config::TestLog</dt> 
<dd>Modifies Test::Builder internals. <p>Still broken as of version: 0.02</p> </dd> 
<dt>Test::Able</dt> 
<dd>Modifies Test::Builder internals. <p>Still broken as of version: 0.11</p> </dd>
</dl> <h2>MAKE ASSERTIONS -&gt; SEND EVENTS</h2> <h3>LEGACY</h3>
<pre>    use Test::Builder;
    # A majority of tools out there do this:
    # my $TB = Test::Builder-&gt;new;
    # This works, but has always been wrong, forcing Test::Builder to implement
    # subtests as a horrific hack. It also causes problems for tools that try
    # to replace the singleton (also discouraged).
    sub my_ok($;$) {
        my ($bool, $name) = @_;
        my $TB = Test::Builder-&gt;new;
        $TB-&gt;ok($bool, $name);
    }
    sub my_diag($) {
        my ($msg) = @_;
        my $TB = Test::Builder-&gt;new;
        $TB-&gt;diag($msg);
    }
</pre> <h3>TEST2</h3>
<pre>    use Test2::API qw/context/;
    sub my_ok($;$) {
        my ($bool, $name) = @_;
        my $ctx = context();
        $ctx-&gt;ok($bool, $name);
        $ctx-&gt;release;
    }
    sub my_diag($) {
        my ($msg) = @_;
        my $ctx = context();
        $ctx-&gt;diag($msg);
        $ctx-&gt;release;
    }
</pre>
<p>The context object has API compatible implementations of the following methods:</p>
<dl> 
<dt>ok($bool, $name)</dt> 
 
<dt>diag(@messages)</dt> 
 
<dt>note(@messages)</dt> 
 
<dt>subtest($name, $code)</dt> 

</dl>
<p>If you are looking for helpers with &quot;is&quot;, &quot;like&quot;, and others, see Test2::Suite.</p> <h2>WRAP EXISTING TOOLS</h2> <h3>LEGACY</h3>
<pre>    use Test::More;
    sub exclusive_ok {
        my ($bool1, $bool2, $name) = @_;
        # Ensure errors are reported 1 level higher
        local $Test::Builder::Level = $Test::Builder::Level + 1;
        $ok = $bool1 || $bool2;
        $ok &amp;&amp;= !($bool1 &amp;&amp; $bool2);
        ok($ok, $name);
        return $bool;
    }
</pre>
<p>Every single tool in the chain from this, to &quot;ok&quot;, to anything &quot;ok&quot; calls needs to increment the $Level variable. When an error occurs Test::Builder will do a trace to the stack frame determined by $Level, and report that file+line as the one where the error occurred. If you or any other tool you use forgets to set $Level then errors will be reported to the wrong place.</p> <h3>TEST2</h3>
<pre>    use Test::More;
    sub exclusive_ok {
        my ($bool1, $bool2, $name) = @_;
        # Grab and store the context, even if you do not need to use it
        # directly.
        my $ctx = context();
        $ok = $bool1 || $bool2;
        $ok &amp;&amp;= !($bool1 &amp;&amp; $bool2);
        ok($ok, $name);
        $ctx-&gt;release;
        return $bool;
    }
</pre>
<p>Instead of using $Level to perform a backtrace, Test2 uses a context object. In this sample you create a context object and store it. This locks the context (errors report 1 level up from here) for all wrapped tools to find. You do not need to use the context object, but you do need to store it in a variable. Once the sub ends the $ctx variable is destroyed which lets future tools find their own.</p> <h2>USING UTF8</h2> <h3>LEGACY</h3>
<pre>    # Set the mode BEFORE anything loads Test::Builder
    use open ':std', ':encoding(utf8)';
    use Test::More;
</pre>
<p>Or</p>

<pre>    # Modify the filehandles
    my $builder = Test::More-&gt;builder;
    binmode $builder-&gt;output,         &quot;:encoding(utf8)&quot;;
    binmode $builder-&gt;failure_output, &quot;:encoding(utf8)&quot;;
    binmode $builder-&gt;todo_output,    &quot;:encoding(utf8)&quot;;
</pre> <h3>TEST2</h3>
<pre>    use Test2::API qw/test2_stack/;
    test2_stack-&gt;top-&gt;format-&gt;encoding('utf8');
</pre>
<p>Though a much better way is to use the Test2::Plugin::UTF8 plugin, which is part of Test2::Suite.</p> <h2>AUTHORS, CONTRIBUTORS AND REVIEWERS</h2>
<p>The following people have all contributed to this document in some way, even if only for review.</p>
<dl> 
<dt>Chad Granum (EXODIST) &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINER</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>

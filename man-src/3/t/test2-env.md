---
title: "Test2::Env(3)"
name: "test2-env"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-env/"
description: "Test2::Env – Documentation for environment variables used or set by Test2."
---

<p>Test2::Env – Documentation for environment variables used or set by Test2.</p> <h2>DESCRIPTION</h2>
<p>This is a list of environment variables that are either set by, or read by Test2.</p> <h2>AUTHOR_TESTING</h2>
<p>This env var is read by Test2. When set Test2 will run tests that are normally skipped unless a module author is doing extra author-specific testing.</p> <h2>AUTOMATED_TESTING</h2>
<p>This env var is read by Test2. When set this indicates the tests are run by an automated system and no human interaction is possible.</p>
<p>See Test2::Require::AuthorTesting.</p> <h2>EXTENDED_TESTING</h2>
<p>This env var is read by Test2. When set it indicates some extended testing that should normally be skipped will be run.</p>
<p>See Test2::Require::ExtendedTesting.</p> <h2>HARNESS_ACTIVE</h2>
<p>This env var is read by Test2. It is usually set by &quot;prove&quot; (Test::Harness) or &quot;yath&quot; (App::Yath).</p> <h2>NONINTERACTIVE_TESTING</h2>
<p>This env var is read by Test2. When set this indicates the testing will not be interactive.</p>
<p>See Test2::Require::NonInteractiveTesting.</p> <h2>RELEASE_TESTING</h2>
<p>This env var is read by Test2. When set this indicates that release testing is being done, which may run more tests than normal.</p>
<p>See Test2::Require::ReleaseTesting.</p> <h2>T2_FORMATTER</h2>
<p>This can be used to set the formatter that Test2 will use. If set to a string without a '+' prefix, then 'Test2::Formatter::' will be added to the start of the module name. If '+' is present it will be stripped and no further modification will be made to the module name.</p> <h2>T2_IN_PRELOAD</h2>
<p>Test2 sets this when preload mode is active. This is mainly used by App::Yath and similar tools that preload Test2, then fork to run tests.</p> <h2>TABLE_TERM_SIZE</h2>
<p>This is used to set a terminal width for things like diagnostic message tables.</p> <h2>TEST2_ACTIVE</h2>
<p>Test2 sets this variable when tests are running.</p> <h2>TEST2_ENABLE_PLUGINS</h2>
<p>This can be used to force plugins to be loaded whent he Test2 API is loaded. It takes a list of one or more plugin names seperated by comma. If the module name does not have a '+' in front of it then the &quot;Test2::Plugin::&quot; namespace is assumed and added. If a '+' is present at the start of a module name it will be stripped and no further modification will be made.</p>
<p>Examples:</p>

<pre>    TEST2_ENABLE_PLUGINS=BailOnFail
    Test2_ENABLE_PLUGINS=SRand,+My::Plugin::Name
</pre> <h2>TEST_ACTIVE</h2>
<p>Set by Test2 when tests are running.</p> <h2>TS_MAX_DELTA</h2>
<p>Used to determine how many max lines of output will be provided when <b>is()</b> finds a deep data strucgture mismatch.</p> <h2>SOURCE</h2>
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

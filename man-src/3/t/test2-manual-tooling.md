---
title: "Test2::Manual::Tooling(3)"
name: "test2-manual-tooling"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-tooling/"
description: "Test2::Manual::Tooling – Manual page for tool authors."
---

<p>Test2::Manual::Tooling – Manual page for tool authors.</p> <h2>DESCRIPTION</h2>
<p>This section covers writing new tools, plugins, and other Test2 components.</p> <h2>TOOL TUTORIALS</h2> <h3>FIRST TOOL</h3>
<p>Test2::Manual::Tooling::FirstTool - Introduction to writing tools by cloning <b>ok()</b>.</p> <h3>MOVING FROM Test::Builder</h3>
<p>Test2::Manual::Tooling::TestBuilder - This section maps Test::Builder methods to Test2 concepts.</p> <h3>NESTING TOOLS</h3>
<p>Test2::Manual::Tooling::Nesting - How to call other tools from your tool.</p> <h3>TOOLS WITH SUBTESTS</h3>
<p>Test2::Manual::Tooling::Subtest - How write tools that make use of subtests.</p> <h3>TESTING YOUR TEST TOOLS</h3>
<p>Test2::Manual::Tooling::Testing - How to write tests for your test tools.</p> <h2>PLUGIN TUTORIALS</h2> <h3>TAKING ACTION WHEN A NEW TOOL STARTS</h3>
<p>Test2::Manual::Tooling::Plugin::ToolStarts - How to add behaviors that occur when a tool starts work.</p> <h3>TAKING ACTION AFTER A TOOL IS DONE</h3>
<p>Test2::Manual::Tooling::Plugin::ToolCompletes - How to add behaviors that occur when a tool completes work.</p> <h3>TAKING ACTION AT THE END OF TESTING</h3>
<p>Test2::Manual::Tooling::Plugin::TestingDone - How to add behaviors that occur when testing is complete (IE done_testing, or end of test).</p> <h3>TAKING ACTION JUST BEFORE EXIT</h3>
<p>Test2::Manual::Tooling::Plugin::TestExit - How to safely add pre-exit behaviors.</p> <h2>WRITING A SIMPLE JSONL FORMATTER</h2>
<p>Test2::Manual::Tooling::Formatter - How to write a custom formatter, in our case a JSONL formatter.</p> <h2>WHERE TO FIND HOOKS AND APIS</h2>
<dl> 
<dt>global API</dt> 
<dd>Test2::API is the global API. This is primarily used by plugins that provide global behavior.</dd> 
<dt>In hubs</dt> 
<dd>Test2::Hub is the base class for all hubs. This is where hooks for manipulating events, or running things at the end of testing live.</dd>
</dl> <h2>SEE ALSO</h2>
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

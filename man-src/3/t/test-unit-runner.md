---
title: "Test::Unit::Runner(3)"
name: "test-unit-runner"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-unit-runner/"
description: "Test::Unit::Runner – abstract base class for test runners"
---

<p>Test::Unit::Runner – abstract base class for test runners</p> <h2>SYNOPSIS</h2>
<pre><code>    my $runner = Test::Unit::TestRunner-&gt;new();
    $runner-&gt;filter(@filter_tokens);
    $runner-&gt;start(...);</code></pre><h2>DESCRIPTION</h2>
<p>This class is a parent class of all test runners, and hence is not intended to be used directly. It provides functionality such as state (e.g. run-time options) available to all runner classes.</p> <h3><b>suites_running()</b></h3>
<p>Returns an array stack of the current suites running. When a new suite is started, it is pushed on the stack, and it is popped on completion. Hence the first element in the returned array is the top-level suite, and the last is the innermost suite.</p> <h3>filter([ @tokens ])</h3>
<p>Set the runner's filter tokens to the given list.</p> <h3><b>reset_filter()</b></h3>
<p>Clears the current filter.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2000-2002, 2005 the PerlUnit Development Team (see Test::Unit or the <i>AUTHORS</i> file included in this distribution).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Test::Unit::HarnessUnit, Test::Unit::TestRunner, Test::Unit::TkTestRunner</p>

---
title: "Test::Unit::Runner::Terminal(3)"
name: "test-unit-runner-terminal"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-unit-runner-terminal/"
description: "Test::Unit::Runner::Terminal – unit testing framework helper class"
---

<p>Test::Unit::Runner::Terminal – unit testing framework helper class</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Unit::Runner::Terminal;
    my $testrunner = Test::Unit::Runner::Terminal-&gt;new();
    $testrunner-&gt;start($my_test_class);</code></pre><h2>DESCRIPTION</h2>
<p>This class is a test runner for the command line style use of the testing framework.</p>
<p>It is similar to its parent class, Test::Unit::TestRunner, but it uses terminal escape sequences to continually update a more informative status report as the runner progresses through the tests than just a string of dots, E's and F's. The status report indicates the number of tests run, the number of failures and errors encountered, which test is currently being run, and where it lives in the suite hierarchy.</p>
<p>The class needs one argument, which is the name of the class encapsulating the tests to be run.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-wait</dt> 
<dd>wait for user confirmation between tests</dd> 
<dt>-v</dt> 
<dd>version info</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (c) 2000-2002, 2005 the PerlUnit Development Team (see Test::Unit or the <i>AUTHORS</i> file included in this distribution).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Test::Unit::TestCase</li> <li>Test::Unit::Listener</li> <li>Test::Unit::TestSuite</li> <li>Test::Unit::Result</li> <li>Test::Unit::TkTestRunner</li> <li>For further examples, take a look at the framework self test collection (t::tlib::AllTests).</li>
</ul>

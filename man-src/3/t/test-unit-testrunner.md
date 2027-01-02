---
title: "Test::Unit::TestRunner(3)"
name: "test-unit-testrunner"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-unit-testrunner/"
description: "Test::Unit::TestRunner – unit testing framework helper class"
---

<p>Test::Unit::TestRunner – unit testing framework helper class</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Unit::TestRunner;
    my $testrunner = Test::Unit::TestRunner-&gt;new();
    $testrunner-&gt;start($my_test_class);</code></pre><h2>DESCRIPTION</h2>
<p>This class is the test runner for the command line style use of the testing framework.</p>
<p>It is used by simple command line tools like the <i>TestRunner.pl</i> script provided.</p>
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

---
title: "Test::Unit::TkTestRunner(3)"
name: "test-unit-tktestrunner"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-unit-tktestrunner/"
description: "Test::Unit::TkTestRunner – unit testing framework helper class"
---

<p>Test::Unit::TkTestRunner – unit testing framework helper class</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Unit::TkTestRunner;
    Test::Unit::TkTestRunner::main($my_testcase_class);</code></pre><h2>DESCRIPTION</h2>
<p>This class is the test runner for the GUI style use of the testing framework.</p>
<p>It is used by simple command line tools like the <i>TkTestRunner.pl</i> script provided.</p>
<p>The class needs as arguments the names of the classes encapsulating the tests to be run.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2000-2002, 2005 the PerlUnit Development Team (see Test::Unit or the <i>AUTHORS</i> file included in this distribution).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Test::Unit::Loader</li> <li>Test::Unit::Listener</li> <li>Test::Unit::Result</li> <li>Test::Unit::TestRunner</li> <li>Test::Unit::TestCase</li> <li>Test::Unit::TestSuite</li> <li>For further examples, take a look at the framework self test collection (t::tlib::AllTests).</li>
</ul>

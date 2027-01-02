---
title: "Test::Unit::TestSuite(3)"
name: "test-unit-testsuite"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-unit-testsuite/"
description: "Test::Unit::TestSuite – unit testing framework base class"
---

<p>Test::Unit::TestSuite – unit testing framework base class</p> <h2>SYNOPSIS</h2>
<pre><code>    package MySuite;
    use base qw(Test::Unit::TestSuite);
    sub name { 'My very own test suite' }
    sub include_tests { qw(MySuite1 MySuite2 MyTestCase1 ...) }</code></pre><p>This is the easiest way of building suites; there are many more. Read on ...</p><h2>DESCRIPTION</h2>
<p>This class provides the functionality for building test suites in several different ways.</p>
<p>Any module can be a test suite runnable by the framework if it provides a suite() method which returns a &quot;Test::Unit::TestSuite&quot; object, e.g.</p>

<pre>    use Test::Unit::TestSuite;
    # more code here ...
    sub suite {
        my $class = shift;
        # Create an empty suite.
        my $suite = Test::Unit::TestSuite-&gt;empty_new(&quot;A Test Suite&quot;);
        # Add some tests to it via $suite-&gt;add_test() here
        return $suite;
    }
</pre>
<p>This is useful if you want your test suite to be contained in the module it tests, for example.</p>
<p>Alternatively, you can have &quot;standalone&quot; test suites, which inherit directly from &quot;Test::Unit::TestSuite&quot;, e.g.:</p>

<pre>    package MySuite;
    use base qw(Test::Unit::TestSuite);
    sub new {
        my $class = shift;
        my $self = $class-&gt;SUPER::empty_new();
        # Build your suite here
        return $self;
    }
    sub name { 'My very own test suite' }
</pre>
<p>or if your new() is going to do nothing more interesting than add tests from other suites and testcases via add_test(), you can use the include_tests() method as shorthand:</p>

<pre>    package MySuite;
    use base qw(Test::Unit::TestSuite);
    sub name { 'My very own test suite' }
    sub include_tests { qw(MySuite1 MySuite2 MyTestCase1 ...) }
</pre>
<p>This is the easiest way of building suites.</p> <h2>CONSTRUCTORS</h2> <h3>empty_new ([NAME])</h3>
<pre>    my $suite = Test::Unit::TestSuite-&gt;empty_new('my suite name');
</pre>
<p>Creates a fresh suite with no tests.</p> <h3>new ([ CLASSNAME | TEST ])</h3>
<p>If a test suite is provided as the argument, it merely returns that suite. If a test case is provided, it extracts all test case methods from the test case (see &quot;list_tests&quot; in Test::Unit::TestCase) into a new test suite.</p>
<p>If the class this method is being run in has an &quot;include_tests&quot; method which returns an array of class names, it will also automatically add the tests from those classes into the newly constructed suite object.</p> <h2>METHODS</h2> <h3><b>name()</b></h3>
<p>Returns the suite's human-readable name.</p> <h3><b>names()</b></h3>
<p>Returns an arrayref of the names of all tests in the suite.</p> <h3>list (SHOW_TESTCASES)</h3>
<p>Produces a human-readable indented lists of the suite and the subsuites it contains. If the first parameter is true, also lists any testcases contained in the suite and its subsuites.</p> <h3>add_test (TEST_CLASSNAME | TEST_OBJECT)</h3>
<p>You can add a test object to a suite with this method, by passing either its classname, or the object itself as the argument.</p>
<p>Of course, there are many ways of getting the object too ...</p>

<pre>    # Get and add an existing suite.
    $suite-&gt;add_test('MySuite1');
    # This is exactly equivalent:
    $suite-&gt;add_test(Test::Unit::TestSuite-&gt;new('MySuite1'));
    # So is this, provided MySuite1 inherits from Test::Unit::TestSuite.
    use MySuite1;
    $suite-&gt;add_test(MySuite1-&gt;new());
    # Extract yet another suite by way of suite() method and add it to
    # $suite.
    use MySuite2;
    $suite-&gt;add_test(MySuite2-&gt;suite());
    # Extract test case methods from MyModule::TestCase into a
    # new suite and add it to $suite.
    $suite-&gt;add_test(Test::Unit::TestSuite-&gt;new('MyModule::TestCase'));
</pre> <h2>AUTHOR</h2>
<p>Copyright (c) 2000-2002, 2005 the PerlUnit Development Team (see Test::Unit or the <i>AUTHORS</i> file included in this distribution).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Test::Unit::TestRunner</li> <li>Test::Unit::TkTestRunner</li> <li>For further examples, take a look at the framework self test collection (t::tlib::AllTests).</li>
</ul>

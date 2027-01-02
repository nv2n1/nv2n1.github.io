---
title: "Test::Unit::Procedural(3)"
name: "test-unit-procedural"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-unit-procedural/"
description: "Test::Unit::Procedural – Procedural style unit testing interface"
---

<p>Test::Unit::Procedural – Procedural style unit testing interface</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Unit::Procedural;
    # your code to be tested goes here
    sub foo { return 23 };
    sub bar { return 42 };
    # define tests
    sub test_foo { assert(foo() == 23, "Your message here"); }
    sub test_bar { assert(bar() == 42, "I will be printed if this fails"); }
    # set_up and tear_down are used to
    # prepare and release resources need for testing
    sub set_up    { print "hello world\n"; }
    sub tear_down { print "leaving world again\n"; }
    # run your test
    create_suite();
    run_suite();</code></pre><h2>DESCRIPTION</h2>
<p>Test::Unit::Procedural is the procedural style interface to a sophisticated unit testing framework for Perl that is derived from the JUnit testing framework for Java by Kent Beck and Erich Gamma. While this framework is originally intended to support unit testing in an object-oriented development paradigm (with support for inheritance of tests etc.), Test::Unit::Procedural is intended to provide a simpler interface to the framework that is more suitable for use in a scripting style environment. Therefore, Test::Unit::Procedural does not provide much support for an object-oriented approach to unit testing - if you want that, please have a look at Test::Unit::TestCase.</p>
<p>You test a given unit (a script, a module, whatever) by using Test::Unit::Procedural, which exports the following routines into your namespace:</p>
<dl> 
<dt><b>assert()</b></dt> 
<dd>used to assert that a boolean condition is true</dd> 
<dt><b>create_suite()</b></dt> 
<dd>used to create a test suite consisting of all methods with a name prefix of &quot;test&quot;</dd> 
<dt><b>run_suite()</b></dt> 
<dd>runs the test suite (text output)</dd> 
<dt><b>add_suite()</b></dt> 
<dd>used to add test suites to each other</dd>
</dl>
<p>For convenience, create_suite() will automatically build a test suite for a given package. This will build a test case for each subroutine in the package given that has a name starting with &quot;test&quot; and pack them all together into one TestSuite object for easy testing. If you don't give a package name to create_suite(), the current package is taken as default.</p>
<p>Test output is one status line (a &quot;.&quot; for every successful test run, or an &quot;F&quot; for any failed test run, to indicate progress), one result line (&quot;OK&quot; or &quot;!!!FAILURES!!!&quot;), and possibly many lines reporting detailed error messages for any failed tests.</p>
<p>Please remember, Test::Unit::Procedural is intended to be a simple and convenient interface. If you need more functionality, take the object-oriented approach outlined in Test::Unit::TestCase.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2000-2002, 2005 the PerlUnit Development Team (see Test::Unit or the <i>AUTHORS</i> file included in this distribution).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Test::Unit::TestCase</li> <li>the procedural style examples in the examples directory</li>
</ul>

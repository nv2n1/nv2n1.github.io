---
title: "Test::Unit::Assert(3)"
name: "test-unit-assert"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-unit-assert/"
description: "Test::Unit::Assert – unit testing framework assertion class"
---

<p>Test::Unit::Assert – unit testing framework assertion class</p> <h2>SYNOPSIS</h2>
<pre><code>    # this class is not intended to be used directly,
    # normally you get the functionality by subclassing from
    # Test::Unit::TestCase
    use Test::Unit::TestCase;
    # more code here ...
    $self-&gt;assert($your_condition_here, $your_optional_message_here);
    # or, for regular expression comparisons:
    $self-&gt;assert(qr/some_pattern/, $result);
    # or, for functional style coderef tests:
    $self-&gt;assert(sub {
                      $_[0] == $_[1]
                        or $self-&gt;fail("Expected $_[0], got $_[1]");
                  }, 1, 2);
    # or, for old style regular expression comparisons
    # (strongly deprecated; see warning below)
    $self-&gt;assert(scalar("foo" =~ /bar/), $your_optional_message_here);
    # Or, if you don't mind us guessing
    $self-&gt;assert_equals('expected', $actual [, $optional_message]);
    $self-&gt;assert_equals(1,$actual);
    $self-&gt;assert_not_equals('not expected', $actual [, $optional_message]);
    $self-&gt;assert_not_equals(0,1);
    # Or, if you want to force the comparator
    $self-&gt;assert_num_equals(1,1);
    $self-&gt;assert_num_not_equals(1,0);
    $self-&gt;assert_str_equals('string','string');
    $self-&gt;assert_str_not_equals('stringA', 'stringB');
    # assert defined/undefined status
    $self-&gt;assert_null(undef);
    $self-&gt;assert_not_null('');</code></pre><h2>DESCRIPTION</h2>
<p>This class contains the various standard assertions used within the framework. With the exception of the &quot;assert(CODEREF, @ARGS)&quot;, all the assertion methods take an optional message after the mandatory fields. The message can either be a single string, or a list, which will get concatenated.</p>
<p>Although you can specify a message, it is hoped that the default error messages generated when an assertion fails will be good enough for most cases.</p> <h3>Methods</h3>
<dl> 
<dt>assert_equals(EXPECTED, ACTUAL [, MESSAGE])</dt> 
 
<dt>assert_not_equals(NOTEXPECTED, ACTUAL [, MESSAGE])</dt> 
<dd>The catch all assertions of (in)equality. We make a guess about whether to test for numeric or string (in)equality based on the first argument. If it looks like a number then we do a numeric test, if it looks like a string, we do a string test. <p>If the first argument is an object, we check to see if the '==' operator has been overloaded and use that if it has, otherwise we do the string test.</p> </dd> 
<dt>assert_num_equals</dt> 
 
<dt>assert_num_not_equals</dt> 
<dd>Force numeric comparison with these two.</dd> 
<dt>assert_str_equals</dt> 
 
<dt>assert_str_not_equals</dt> 
<dd>Force string comparison</dd> 
<dt>assert_matches(qr/PATTERN/, STRING [, MESSAGE])</dt> 
 
<dt>assert_does_not_match(qr/PATTERN/, STRING [, MESSAGE])</dt> 
<dd>Assert that STRING does or does not match the PATTERN regex.</dd> 
<dt>assert_deep_equals(A, B [, MESSAGE ])</dt> 
<dd>Assert that reference A is a deep copy of reference B. The references can be complex, deep structures. If they are different, the default message will display the place where they start differing. <p><b>NOTE</b> This is NOT well-tested on circular references. Nor am I quite sure what will happen with filehandles.</p> </dd> 
<dt>assert_null(ARG [, MESSAGE])</dt> 
 
<dt>assert_not_null(ARG [, MESSAGE])</dt> 
<dd>Assert that ARG is defined or not defined.</dd> 
<dt>assert(BOOLEAN [, MESSAGE])</dt> 
<dd>Checks if the BOOLEAN expression returns a true value that is neither a CODE ref nor a REGEXP. Note that MESSAGE is almost non optional in this case, otherwise all the assertion has to go on is the truth or otherwise of the boolean. <p>If you want to use the &quot;old&quot; style for testing regular expression matching, please be aware of this: the arguments to <b>assert()</b> are evaluated in list context, e.g. making a failing regex &quot;pull&quot; the message into the place of the first argument. Since this is usually just plain wrong, please use <b>scalar()</b> to force the regex comparison to yield a useful boolean value.</p> </dd> 
<dt>assert(qr/PATTERN/, ACTUAL [, MESSAGE])</dt> 
<dd>Matches ACTUAL against the PATTERN regex. If you omit MESSAGE, you should get a sensible error message.</dd> 
<dt>assert(CODEREF, @ARGS)</dt> 
<dd>Calls CODEREF-&gt;(@ARGS). Assertion fails if this returns false (or throws Test::Unit::Failure)</dd> 
<dt>assert_raises(EXCEPTION_CLASS, CODEREF [, MESSAGE])</dt> 
<dd>Calls CODEREF-&gt;(). Assertion fails unless an exception of class EXCEPTION_CLASS is raised.</dd> 
<dt>multi_assert(ASSERTION, @ARGSETS)</dt> 
<dd>Calls $self-&gt;assert(ASSERTION, @$ARGSET) for each $ARGSET in @ARGSETS.</dd> 
<dt>ok(@ARGS)</dt> 
<dd>Simulates the behaviour of the Test module. <b>Deprecated.</b></dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (c) 2000-2002, 2005 the PerlUnit Development Team (see Test::Unit or the <i>AUTHORS</i> file included in this distribution).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Test::Unit::Assertion</li> <li>Test::Unit::Assertion::Regexp</li> <li>Test::Unit::Assertion::CodeRef</li> <li>Test::Unit::Assertion::Boolean</li> <li>Test::Unit::TestCase</li> <li>Test::Unit::Exception</li> <li>The framework self-testing suite (t::tlib::AllTests)</li>
</ul>

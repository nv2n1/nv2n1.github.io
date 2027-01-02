---
title: "Test::Unit::TestCase(3)"
name: "test-unit-testcase"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-unit-testcase/"
description: "Test::Unit::TestCase – unit testing framework base class"
---

<p>Test::Unit::TestCase – unit testing framework base class</p> <h2>SYNOPSIS</h2>
<pre><code>    package FooBar;
    use base qw(Test::Unit::TestCase);
    sub new {
        my $self = shift()-&gt;SUPER::new(@_);
        # your state for fixture here
        return $self;
    }
    sub set_up {
        # provide fixture
    }
    sub tear_down {
        # clean up after test
    }
    sub test_foo {
        my $self = shift;
        my $obj = ClassUnderTest-&gt;new(...);
        $self-&gt;assert_not_null($obj);
        $self-&gt;assert_equals('expected result', $obj-&gt;foo);
        $self-&gt;assert(qr/pattern/, $obj-&gt;foobar);
    }
    sub test_bar {
        # test the bar feature
    }</code></pre><h2>DESCRIPTION</h2>
<p>Test::Unit::TestCase is the 'workhorse' of the PerlUnit framework. When writing tests, you generally subclass Test::Unit::TestCase, write &quot;set_up&quot; and &quot;tear_down&quot; functions if you need them, a bunch of &quot;test_*&quot; test methods, then do</p>

<pre>    $ TestRunner.pl My::TestCase::Class
</pre>
<p>and watch as your tests fail/succeed one after another. Or, if you want your tests to work under Test::Harness and the standard perlish 'make test', you'd write a t/foo.t that looked like:</p>

<pre>    use Test::Unit::HarnessUnit;
    my $r = Test::Unit::HarnessUnit-&gt;new();
    $r-&gt;start('My::TestCase::Class');
</pre> <h3>How To Use Test::Unit::TestCase</h3>
<p>(Taken from the JUnit TestCase class documentation)</p>
<p>A test case defines the &quot;fixture&quot; (resources need for testing) to run multiple tests. To define a test case:</p>
<dl> 
<dt>1.</dt> 
<dd>implement a subclass of TestCase</dd> 
<dt>2.</dt> 
<dd>define instance variables that store the state of the fixture (I suppose if you are using Class::MethodMaker this is possible...)</dd> 
<dt>3.</dt> 
<dd>initialize the fixture state by overriding set_up()</dd> 
<dt>4.</dt> 
<dd>clean-up after a test by overriding tear_down().</dd>
</dl>
<p>Implement your tests as methods. By default, all methods that match the regex &quot;/^test/&quot; are taken to be test methods (see &quot;<b>list_tests()</b>&quot; and &quot;<b>get_matching_methods()</b>&quot;). Note that, by default all the tests defined in the current class and all of its parent classes will be run. To change this behaviour, see &quot;NOTES&quot;.</p>
<p>By default, each test runs in its own fixture so there can be no side effects among test runs. Here is an example:</p>

<pre>      package MathTest;
      use base qw(Test::Unit::TestCase);
      sub new {
          my $self = shift()-&gt;SUPER::new(@_);
          $self-&gt;{value_1} = 0;
          $self-&gt;{value_2} = 0;
          return $self;
      }
      sub set_up {
          my $self = shift;
          $self-&gt;{value_1} = 2;
          $self-&gt;{value_2} = 3;
      }
</pre>
<p>For each test implement a method which interacts with the fixture. Verify the expected results with assertions specified by calling &quot;$self-&gt;assert()&quot; with a boolean value.</p>

<pre>      sub test_add {
          my $self = shift;
          my $result = $self-&gt;{value_1} + $self-&gt;{value_2};
          $self-&gt;assert($result == 5);
      }
</pre>
<p>Once the methods are defined you can run them. The normal way to do this uses reflection to implement &quot;run_test&quot;. It dynamically finds and invokes a method. For this the name of the test case has to correspond to the test method to be run. The tests to be run can be collected into a TestSuite. The framework provides different test runners, which can run a test suite and collect the results. A test runner either expects a method suite() as the entry point to get a test to run or it will extract the suite automatically.</p> <h3>Writing Test Methods</h3>
<p>The return value of your test method is completely irrelevant. The various test runners assume that a test is executed successfully if no exceptions are thrown. Generally, you will not have to deal directly with exceptions, but will write tests that look something like:</p>

<pre>    sub test_something {
        my $self = shift;
        # Execute some code which gives some results.
        ...
        # Make assertions about those results
        $self-&gt;assert_equals('expected value', $resultA);
        $self-&gt;assert_not_null($result_object);
        $self-&gt;assert(qr/some_pattern/, $resultB);
    }
</pre>
<p>The assert methods throw appropriate exceptions when the assertions fail, which will generally stringify nicely to give you sensible error reports.</p>
<p>Test::Unit::Assert has more details on the various different &quot;assert&quot; methods.</p>
<p>Test::Unit::Exception describes the Exceptions used within the &quot;Test::Unit::*&quot; framework.</p> <h3>Helper methods</h3>
<dl> 
<dt>make_test_from_coderef (CODEREF, [NAME])</dt> 
<dd>Takes a coderef and an optional name and returns a Test case that inherits from the object on which it was called, which has the coderef installed as its &quot;run_test&quot; method. Class::Inner has more details on how this is generated.</dd> 
<dt>list_tests</dt> 
<dd>Returns the list of test methods in this class and its parents. You can override this in your own classes, but remember to call &quot;SUPER::list_tests&quot; in there too. Uses &quot;get_matching_methods&quot;.</dd> 
<dt>get_matching_methods (REGEXP)</dt> 
<dd>Returns the list of methods in this class matching REGEXP.</dd> 
<dt>set_up</dt> 
 
<dt>tear_down</dt> 
<dd>If you don't have any setup or tear down code that needs to be run, we provide a couple of null methods. Override them if you need to.</dd> 
<dt>annotate (MESSAGE)</dt> 
<dd>You can accumulate helpful debugging for each testcase method via this method, and it will only be outputted if the test fails or encounters an error.</dd>
</dl> <h3>How it All Works</h3>
<p>The PerlUnit framework is achingly complex. The basic idea is that you get to write your tests independently of the manner in which they will be run, either via a &quot;make test&quot; type script, or through one of the provided TestRunners, the framework will handle all that for you. And it does. So for the purposes of someone writing tests, in the majority of cases the answer is 'It just does.'.</p>
<p>Of course, if you're trying to extend the framework, life gets a little more tricky. The core class that you should try and grok is probably Test::Unit::Result, which, in tandem with whichever TestRunner is being used mediates the process of running tests, stashes the results and generally sits at the centre of everything.</p>
<p>Better docs will be forthcoming.</p> <h2>NOTES</h2>
<p>Here's a few things to remember when you're writing your test suite:</p>
<p>Tests are run in 'random' order; the list of tests in your TestCase are generated automagically from its symbol table, which is a hash, so methods aren't sorted there.</p>
<p>If you need to specify the test order, you can do one of the following:</p>
<ul> <li>Set @TESTS  <pre>  our @TESTS = qw(my_test my_test_2);
    </pre> <p>This is the simplest, and recommended way.</p> </li> <li>Override the list_tests() method <p>to return an ordered list of methodnames</p> </li> <li>Provide a suite() method <p>which returns a Test::Unit::TestSuite.</p> </li>
</ul>
<p>However, even if you do manage to specify the test order, be careful, object data will not be retained from one test to another, if you want to use persistent data you'll have to use package lexicals or globals. (Yes, this is probably a bug).</p>
<p>If you only need to restrict which tests are run, there is a filtering mechanism available. Override the filter() method in your testcase class to return a hashref whose keys are filter tokens and whose values are either arrayrefs of test method names or coderefs which take the method name as the sole parameter and return true if and only if it should be filtered, e.g.</p>

<pre>  sub filter {{
      slow =&gt; [ qw(my_slow_test my_really_slow_test) ],
      matching_foo =&gt; sub {
          my $method = shift;
          return $method =~ /foo/;
      }
  }}
</pre>
<p>Then, set the filter state in your runner before the test run starts:</p>

<pre>  # @filter_tokens = ( 'slow', ... );
  $runner-&gt;filter(@filter_tokens);
  $runner-&gt;start(@args);
</pre>
<p>This interface is public, but currently undocumented (see <i>doc/TODO</i>).</p> <h2>BUGS</h2>
<p>See note 1 for at least one bug that's got me scratching my head. There's bound to be others.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2000-2002, 2005 the PerlUnit Development Team (see Test::Unit or the <i>AUTHORS</i> file included in this distribution).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Test::Unit::Assert</li> <li>Test::Unit::Exception</li> <li>Test::Unit::TestSuite</li> <li>Test::Unit::TestRunner</li> <li>Test::Unit::TkTestRunner</li> <li>For further examples, take a look at the framework self test collection (t::tlib::AllTests).</li>
</ul>

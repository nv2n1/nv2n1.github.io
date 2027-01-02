---
title: "Test::Class(3)"
name: "test-class"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-class/"
description: "Test::Class – Easily create test classes in an xUnit/JUnit style"
---

<p>Test::Class – Easily create test classes in an xUnit/JUnit style</p> <h2>VERSION</h2>
<p>version 0.51</p> <h2>SYNOPSIS</h2>
<pre><code>  package Example::Test;
  use base qw(Test::Class);
  use Test::More;
  # setup methods are run before every test method.
  sub make_fixture : Test(setup) {
      my $array = [1, 2];
      shift-&gt;{test_array} = $array;
  }
  # a test method that runs 1 test
  sub test_push : Test {
      my $array = shift-&gt;{test_array};
      push @$array, 3;
      is_deeply($array, [1, 2, 3], 'push worked');
  }
  # a test method that runs 4 tests
  sub test_pop : Test(4) {
      my $array = shift-&gt;{test_array};
      is(pop @$array, 2, 'pop = 2');
      is(pop @$array, 1, 'pop = 1');
      is_deeply($array, [], 'array empty');
      is(pop @$array, undef, 'pop = undef');
  }
  # teardown methods are run after every test method.
  sub teardown : Test(teardown) {
      my $array = shift-&gt;{test_array};
      diag("array = (@$array) after test(s)");
  }</code></pre><p>later in a nearby .t file</p><pre><code>  #! /usr/bin/perl
  use Example::Test;
  # run all the test methods in Example::Test
  Test::Class-&gt;runtests;</code></pre><p>Outputs:</p><pre><code>  1..5
  ok 1 - pop = 2
  ok 2 - pop = 1
  ok 3 - array empty
  ok 4 - pop = undef
  # array = () after test(s)
  ok 5 - push worked
  # array = (1 2 3) after test(s)</code></pre><h2>DESCRIPTION</h2>
<p>Test::Class provides a simple way of creating classes and objects to test your code in an xUnit style.</p>
<p>Built using Test::Builder, it was designed to work with other Test::Builder based modules (Test::More, Test::Differences, Test::Exception, etc.).</p>
<p><i>Note:</i> This module will make more sense, if you are already familiar with the &quot;standard&quot; mechanisms for testing perl code. Those unfamiliar with Test::Harness, Test::Simple, Test::More and friends should go take a look at them now. Test::Tutorial is a good starting point.</p> <h2>INTRODUCTION</h2> <h3>A brief history lesson</h3>
<p>In 1994 Kent Beck wrote a testing framework for Smalltalk called SUnit. It was popular. You can read a copy of his original paper at &lt;http://www.xprogramming.com/testfram.htm&gt;.</p>
<p>Later Kent Beck and Erich Gamma created JUnit for testing Java &lt;http://www.junit.org/&gt;. It was popular too.</p>
<p>Now there are xUnit frameworks for every language from Ada to XSLT. You can find a list at &lt;http://www.xprogramming.com/software.htm&gt;.</p>
<p>While xUnit frameworks are traditionally associated with unit testing they are also useful in the creation of functional/acceptance tests.</p>
<p>Test::Class is (yet another) implementation of xUnit style testing in Perl.</p> <h3>Why you should use Test::Class</h3>
<p>Test::Class attempts to provide simple xUnit testing that integrates simply with the standard perl *.t style of testing. In particular:</p>
<ul> <li>All the advantages of xUnit testing. You can easily create test fixtures and isolate tests. It provides a framework that should be familiar to people who have used other xUnit style test systems.</li> <li>It is built with Test::Builder and should co-exist happily with all other Test::Builder based modules. This makes using test classes in *.t scripts, and refactoring normal tests into test classes, much simpler because:</li>
</ul> <ul> <li>You do not have to learn a new set of new test APIs and can continue using <b>ok()</b>, <b>like()</b>, etc. from Test::More and friends.</li> <li>Skipping tests and todo tests are supported.</li> <li>You can have normal tests and Test::Class classes co-existing in the same *.t script. You don't have to re-write an entire script, but can use test classes as and when it proves useful.</li>
</ul> 
<ul> <li>You can easily package your tests as classes/modules, rather than *.t scripts. This simplifies reuse, documentation and distribution, encourages refactoring, and allows tests to be extended by inheritance.</li> <li>You can have multiple setup/teardown methods. For example have one teardown method to clean up resources and another to check that class invariants still hold.</li> <li>It can make running tests faster. Once you have refactored your *.t scripts into classes they can be easily run from a single script. This gains you the (often considerable) start up time that each separate *.t script takes.</li>
</ul> <h3>Why you should <i>not</i> use Test::Class</h3>
<ul> <li>If your *.t scripts are working fine then don't bother with Test::Class. For simple test suites it is almost certainly overkill. Don't start thinking about using Test::Class until issues like duplicate code in your test scripts start to annoy.</li> <li>If you are distributing your code it is yet another module that the user has to have to run your tests (unless you distribute it with your test suite of course).</li> <li>If you are used to the TestCase/Suite/Runner class structure used by JUnit and similar testing frameworks you may find Test::Unit more familiar (but try reading &quot;HELP FOR CONFUSED JUNIT USERS&quot; before you give up).</li>
</ul> <h2>TEST CLASSES</h2>
<p>A test class is just a class that inherits from Test::Class. Defining a test class is as simple as doing:</p>

<pre>  package Example::Test;
  use base qw(Test::Class);
</pre>
<p>Since Test::Class does not provide its own test functions, but uses those provided by Test::More and friends, you will nearly always also want to have:</p>

<pre>  use Test::More;
</pre>
<p>to import the test functions into your test class.</p> <h2>METHOD TYPES</h2>
<p>There are three different types of method you can define using Test::Class.</p> <h3>1) Test methods</h3>
<p>You define test methods using the Test attribute. For example:</p>

<pre>  package Example::Test;
  use base qw(Test::Class);
  use Test::More;
  sub subtraction : Test {
      is( 2-1, 1, 'subtraction works' );
  }
</pre>
<p>This declares the &quot;subtraction&quot; method as a test method that runs one test.</p>
<p>If your test method runs more than one test, you should put the number of tests in brackets like this:</p>

<pre>  sub addition : Test(2) {
      is(10 + 20, 30, 'addition works');
      is(20 + 10, 30, '  both ways');
  }
</pre>
<p>If you don't know the number of tests at compile time you can use &quot;no_plan&quot; like this.</p>

<pre>  sub check_class : Test(no_plan) {
      my $objects = shift-&gt;{objects};
      isa_ok($_, &quot;Object&quot;) foreach @$objects;
  }
</pre>
<p>or use the :Tests attribute, which acts just like &quot;:Test&quot; but defaults to &quot;no_plan&quot; if no number is given:</p>

<pre>  sub check_class : Tests {
      my $objects = shift-&gt;{objects};
      isa_ok($_, &quot;Object&quot;) foreach @$objects;
  }
</pre> <h3>2) Setup and teardown methods</h3>
<p>Setup and teardown methods are run before and after every test. For example:</p>

<pre>  sub before : Test(setup)    { diag(&quot;running before test&quot;) }
  sub after  : Test(teardown) { diag(&quot;running after test&quot;) }
</pre>
<p>You can use setup and teardown methods to create common objects used by all of your test methods (a test <i>fixture</i>) and store them in your Test::Class object, treating it as a hash. For example:</p>

<pre>  sub pig : Test(setup) {
      my $self = shift;
      $self-&gt;{test_pig} = Pig-&gt;new;
  }
  sub born_hungry : Test {
      my $pig = shift-&gt;{test_pig};
      is($pig-&gt;hungry, 'pigs are born hungry');
  }
  sub eats : Test(3) {
      my $pig = shift-&gt;{test_pig};
      ok(  $pig-&gt;feed,   'pig fed okay');
      ok(! $pig-&gt;hungry, 'fed pig not hungry');
      ok(! $pig-&gt;feed,   'cannot feed full pig');
  }
</pre>
<p>You can also declare setup and teardown methods as running tests. For example you could check that the test pig survives each test method by doing:</p>

<pre>  sub pig_alive : Test(teardown =&gt; 1) {
      my $pig = shift-&gt;{test_pig};
      ok($pig-&gt;alive, 'pig survived tests' );
  }
</pre> <h3>3) Startup and shutdown methods</h3>
<p>Startup and shutdown methods are like setup and teardown methods for the whole test class. All the startup methods are run once when you start running a test class. All the shutdown methods are run once just before a test class stops running.</p>
<p>You can use these to create and destroy expensive objects that you don't want to have to create and destroy for every test - a database connection for example:</p>

<pre>  sub db_connect : Test(startup) {
      shift-&gt;{dbi} = DBI-&gt;connect;
  }
  sub db_disconnect : Test(shutdown) {
      shift-&gt;{dbi}-&gt;disconnect;
  }
</pre>
<p>Just like setup and teardown methods you can pass an optional number of tests to startup and shutdown methods. For example:</p>

<pre>  sub example : Test(startup =&gt; 1) {
      ok(1, 'a startup method with one test');
  }
</pre>
<p>If you want to run an unknown number of tests within your startup method, you need to say e.g.</p>

<pre>  sub example : Test(startup =&gt; no_plan) {
     ok(1, q{The first of many tests that don't want to have to count});
     ...
  }
</pre>
<p>as the : Tests attribute behaves exactly like : Test in this context.</p>
<p>If a startup method has a failing test or throws an exception then all other tests for the current test object are ignored.</p> <h2>RUNNING TESTS</h2>
<p>You run test methods with <b>runtests()</b>. Doing:</p>

<pre>  Test::Class-&gt;runtests
</pre>
<p>runs all of the test methods in every loaded test class. This allows you to easily load multiple test classes in a *.t file and run them all.</p>

<pre>  #! /usr/bin/perl
  # load all the test classes I want to run
  use Foo::Test;
  use Foo::Bar::Test;
  use Foo::Fribble::Test;
  use Foo::Ni::Test;
  # and run them all
  Test::Class-&gt;runtests;
</pre>
<p>You can use Test::Class::Load to automatically load all the test classes in a given set of directories.</p>
<p>If you need finer control you can create individual test objects with <b>new()</b>. For example to just run the tests in the test class &quot;Foo::Bar::Test&quot; you can do:</p>

<pre>  Example::Test-&gt;new-&gt;runtests
</pre>
<p>You can also pass <b>runtests()</b> a list of test objects to run. For example:</p>

<pre>  my $o1 = Example::Test-&gt;new;
  my $o2 = Another::Test-&gt;new;
  # runs all the tests in $o1 and $o2
  $o1-&gt;runtests($o2);
</pre>
<p>Since, by definition, the base Test::Class has no tests, you could also have written:</p>

<pre>  my $o1 = Example::Test-&gt;new;
  my $o2 = Another::Test-&gt;new;
  Test::Class-&gt;runtests($o1, $o2);
</pre>
<p>If you pass <b>runtests()</b> class names it will automatically create test objects for you, so the above can be written more compactly as:</p>

<pre>  Test::Class-&gt;runtests(qw( Example::Test Another::Test ))
</pre>
<p>In all of the above examples <b>runtests()</b> will look at the number of tests both test classes run and output an appropriate test header for Test::Harness automatically.</p>
<p>What happens if you run test classes and normal tests in the same script? For example:</p>

<pre>  Test::Class-&gt;runtests;
  ok(Example-&gt;new-&gt;foo, 'a test not in the test class');
  ok(Example-&gt;new-&gt;bar, 'ditto');
</pre>
<p>Test::Harness will complain that it saw more tests than it expected since the test header output by <b>runtests()</b> will not include the two normal tests.</p>
<p>To overcome this problem you can pass an integer value to <b>runtests()</b>. This is added to the total number of tests in the test header. So the problematic example can be rewritten as follows:</p>

<pre>  Test::Class-&gt;runtests(+2);
  ok(Example-&gt;new-&gt;foo, 'a test not in the test class');
  ok(Example-&gt;new-&gt;bar, 'ditto');
</pre>
<p>If you prefer to write your test plan explicitly you can use <b>expected_tests()</b> to find out the number of tests a class/object is expected to run.</p>
<p>Since <b>runtests()</b> will not output a test plan if one has already been set, the previous example can be written as:</p>

<pre>  plan tests =&gt; Test::Class-&gt;expected_tests(+2);
  Test::Class-&gt;runtests;
  ok(Example-&gt;new-&gt;foo, 'a test not in the test class');
  ok(Example-&gt;new-&gt;bar, 'ditto');
</pre>
<p><i>Remember:</i> Test objects are just normal perl objects. Test classes are just normal perl classes. Setup, test and teardown methods are just normal methods. You are completely free to have other methods in your class that are called from your test methods, or have object specific &quot;new&quot; and &quot;DESTROY&quot; methods.</p>
<p>In particular you can override the <b>new()</b> method to pass parameters to your test object, or re-define the number of tests a method will run. See <b>num_method_tests()</b> for an example.</p> <h2>TEST DESCRIPTIONS</h2>
<p>The test functions you import from Test::More and other Test::Builder based modules usually take an optional third argument that specifies the test description, for example:</p>

<pre>  is $something, $something_else, 'a description of my test';
</pre>
<p>If you do not supply a test description, and the test function does not supply its own default, then Test::Class will use the name of the currently running test method, replacing all &quot;_&quot; characters with spaces so:</p>

<pre>  sub one_plus_one_is_two : Test {
      is 1+1, 2;
  }
</pre>
<p>will result in:</p>

<pre>  ok 1 - one plus one is two
</pre> <h2>RUNNING ORDER OF METHODS</h2>
<p>Methods of each type are run in the following order:</p>
<dl> 
<dt>1.</dt> 
<dd>All of the startup methods in alphabetical order</dd> 
<dt>2.</dt> 
<dd>For each test method, in alphabetical order:</dd>
</dl> <ul> <li>All of the setup methods in alphabetical order</li> <li>The test method.</li> <li>All of the teardown methods in alphabetical order</li>
</ul> 
<dl> 
<dt>3.</dt> 
<dd>All of the shutdown methods in alphabetical order.</dd>
</dl>
<p>Most of the time you should not care what order tests are run in, but it can occasionally be useful to force some test methods to be run early. For example:</p>

<pre>  sub _check_new {
      my $self = shift;
      isa_ok(Object-&gt;new, &quot;Object&quot;) or $self-&gt;BAILOUT('new fails!');
  }
</pre>
<p>The leading &quot;_&quot; will force the above method to run first - allowing the entire suite to be aborted before any other test methods run.</p> <h2>HANDLING EXCEPTIONS</h2>
<p>If a startup, setup, test, teardown or shutdown method dies then <b>runtests()</b> will catch the exception and fail any remaining test. For example:</p>

<pre>  sub test_object : Test(2) {
      my $object = Object-&gt;new;
      isa_ok( $object, &quot;Object&quot; ) or die &quot;could not create object\n&quot;;
      ok( $object-&gt;open, &quot;open worked&quot; );
  }
</pre>
<p>will produce the following if the first test failed:</p>

<pre>  not ok 1 - The object isa Object
  #   Failed test 'The object isa Object'
  #   at /Users/adrianh/Desktop/foo.pl line 14.
  #   (in MyTest-&gt;test_object)
  #     The object isn't defined
  not ok 2 - test_object died (could not create object)
  #   Failed test 'test_object died (could not create object)'
  #   at /Users/adrianh/Desktop/foo.pl line 19.
  #   (in MyTest-&gt;test_object)
</pre>
<p>This can considerably simplify testing code that throws exceptions.</p>
<p>Rather than having to explicitly check that the code exited normally (e.g. with &quot;lives_ok&quot; in Test::Exception) the test will fail automatically - without aborting the other test methods. For example contrast:</p>

<pre>  use Test::Exception;
  my $file;
  lives_ok { $file = read_file('test.txt') } 'file read';
  is($file, &quot;content&quot;, 'test file read');
</pre>
<p>with:</p>

<pre>  sub read_file : Test {
      is(read_file('test.txt'), &quot;content&quot;, 'test file read');
  }
</pre>
<p>If more than one test remains after an exception then the first one is failed, and the remaining ones are skipped.</p>
<p>If the setup method of a test method dies, then all of the remaining setup and shutdown methods are also skipped.</p>
<p>Since startup methods will usually be creating state needed by all the other test methods, an exception within a startup method will prevent all other test methods of that class running.</p> <h2>RETURNING EARLY</h2>
<p>If a test method returns before it has run all of its tests, by default the missing tests are deemed to have been skipped; see &quot;Skipped Tests&quot; for more information.</p>
<p>However, if the class's &quot;fail_if_returned_early&quot; method returns true, then the missing tests will be deemed to have failed. For example,</p>

<pre>  package MyClass;
  use base 'Test::Class';
  sub fail_if_returned_early { 1 }
  sub oops : Tests(8) {
    for (my $n=1; $n*$n&lt;50; ++$n) {
      ok 1, &quot;$n squared is less than fifty&quot;;
    }
  }
</pre> <h2>RETURNING LATE</h2>
<p>If a test method runs too many tests, by default the test plan succeeds.</p>
<p>However, if the class's &quot;fail_if_returned_late&quot; method returns true, then the extra tests will trigger a failure. For example,</p>

<pre>  package MyClass;
  use base 'Test::Class';
  sub fail_if_returned_late { 1 }
  sub oops : Tests(1) {
    ok 1, &quot;just a simple test&quot;;
    ok 1, &quot;just a simple test&quot;; #oops I copied and pasted too many tests
  }
</pre> <h2>SKIPPED TESTS</h2>
<p>You can skip the rest of the tests in a method by returning from the method before all the test have finished running (but see &quot;Returning Early&quot; for how to change this). The value returned is used as the reason for the tests being skipped.</p>
<p>This makes managing tests that can be skipped for multiple reasons very simple. For example:</p>

<pre>  sub flying_pigs : Test(5) {
      my $pig = Pig-&gt;new;
      isa_ok($pig, 'Pig')           or return(&quot;cannot breed pigs&quot;)
      can_ok($pig, 'takeoff')       or return(&quot;pigs don't fly here&quot;);
      ok($pig-&gt;takeoff, 'takeoff')  or return(&quot;takeoff failed&quot;);
      ok( $pig-&gt;altitude &gt; 0, 'Pig is airborne' );
      ok( $pig-&gt;airspeed &gt; 0, '  and moving'    );
  }
</pre>
<p>If you run this test in an environment where &quot;Pig-&gt;new&quot; worked and the takeoff method existed, but failed when ran, you would get:</p>

<pre>  ok 1 - The object isa Pig
  ok 2 - can takeoff
  not ok 3 - takeoff
  ok 4 # skip takeoff failed
  ok 5 # skip takeoff failed
</pre>
<p>You can also skip tests just as you do in Test::More or Test::Builder - see &quot;Conditional tests&quot; in Test::More for more information.</p>
<p><i>Note:</i> if you want to skip tests in a method with &quot;no_plan&quot; tests then you have to explicitly skip the tests in the method - since Test::Class cannot determine how many tests (if any) should be skipped:</p>

<pre>  sub test_objects : Tests {
      my $self = shift;
      my $objects = $self-&gt;{objects};
      if (@$objects) {
          isa_ok($_, &quot;Object&quot;) foreach (@$objects);
      } else {
          $self-&gt;builder-&gt;skip(&quot;no objects to test&quot;);
      }
  }
</pre>
<p>Another way of overcoming this problem is to explicitly set the number of tests for the method at run time using <b>num_method_tests()</b> or &quot;num_tests&quot;.</p>
<p>You can make a test class skip all of its tests by setting <b>SKIP_CLASS()</b> before <b>runtests()</b> is called.</p> <h2>TO DO TESTS</h2>
<p>You can create todo tests just as you do in Test::More and Test::Builder using the $TODO variable. For example:</p>

<pre>  sub live_test : Test  {
      local $TODO = &quot;live currently unimplemented&quot;;
      ok(Object-&gt;live, &quot;object live&quot;);
  }
</pre>
<p>See &quot;Todo tests&quot; in Test::Harness for more information.</p> <h2>EXTENDING TEST CLASSES BY INHERITANCE</h2>
<p>You can extend test methods by inheritance in the usual way. For example consider the following test class for a &quot;Pig&quot; object.</p>

<pre>  package Pig::Test;
  use base qw(Test::Class);
  use Test::More;
  sub testing_class { &quot;Pig&quot; }
  sub new_args { (-age =&gt; 3) }
  sub setup : Test(setup) {
      my $self = shift;
      my $class = $self-&gt;testing_class;
      my @args = $self-&gt;new_args;
      $self-&gt;{pig} = $class-&gt;new( @args );
  }
  sub _creation : Test {
      my $self = shift;
      isa_ok($self-&gt;{pig}, $self-&gt;testing_class)
              or $self-&gt;FAIL_ALL('Pig-&gt;new failed');
  }
  sub check_fields : Test {
      my $pig = shift-&gt;{pig}
      is($pig-&gt;age, 3, &quot;age accessed&quot;);
  }
</pre>
<p>Next consider &quot;NamedPig&quot; a subclass of &quot;Pig&quot; where you can give your pig a name.</p>
<p>We want to make sure that all the tests for the &quot;Pig&quot; object still work for &quot;NamedPig&quot;. We can do this by subclassing &quot;Pig::Test&quot; and overriding the &quot;testing_class&quot; and &quot;new_args&quot; methods.</p>

<pre>  package NamedPig::Test;
  use base qw(Pig::Test);
  use Test::More;
  sub testing_class { &quot;NamedPig&quot; }
  sub new_args { (shift-&gt;SUPER::new_args, -name =&gt; 'Porky') }
</pre>
<p>Now we need to test the name method. We could write another test method, but we also have the option of extending the existing &quot;check_fields&quot; method.</p>

<pre>  sub check_fields : Test(2) {
      my $self = shift;
      $self-&gt;SUPER::check_fields;
      is($self-&gt;{pig}-&gt;name, 'Porky', 'name accessed');
  }
</pre>
<p>While the above works, the total number of tests for the method is dependent on the number of tests in its &quot;SUPER::check_fields&quot;. If we add a test to &quot;Pig::Test-&gt;check_fields&quot; we will also have to update the number of tests of &quot;NamedPig::test-&gt;check_fields&quot;.</p>
<p>Test::Class allows us to state explicitly that we are adding tests to an existing method by using the &quot;+&quot; prefix. Since we are adding a single test to &quot;check_fields&quot;, it can be rewritten as:</p>

<pre>  sub check_fields : Test(+1) {
      my $self = shift;
      $self-&gt;SUPER::check_fields;
      is($self-&gt;{pig}-&gt;name, 'Porky', 'name accessed');
  }
</pre>
<p>With the above definition you can add tests to &quot;check_fields&quot; in &quot;Pig::Test&quot; without affecting &quot;NamedPig::Test&quot;.</p> <h2>RUNNING INDIVIDUAL TESTS</h2>
<p><b>NOTE:</b> The exact mechanism for running individual tests is likely to change in the future.</p>
<p>Sometimes you just want to run a single test. Commenting out other tests or writing code to skip them can be a hassle, so you can specify the &quot;TEST_METHOD&quot; environment variable. The value is expected to be a valid regular expression and, if present, only runs test methods whose names match the regular expression. Startup, setup, teardown and shutdown tests will still be run.</p>
<p>One easy way of doing this is by specifying the environment variable <i>before</i> the &quot;runtests&quot; method is called.</p>
<p>Running a test named &quot;customer_profile&quot;:</p>

<pre> #! /usr/bin/perl
 use Example::Test;
 $ENV{TEST_METHOD} = 'customer_profile';
 Test::Class-&gt;runtests;
</pre>
<p>Running all tests with &quot;customer&quot; in their name:</p>

<pre> #! /usr/bin/perl
 use Example::Test;
 $ENV{TEST_METHOD} = '.*customer.*';
 Test::Class-&gt;runtests;
</pre>
<p>If you specify an invalid regular expression, your tests will not be run:</p>

<pre> #! /usr/bin/perl
 use Example::Test;
 $ENV{TEST_METHOD} = 'C++';
 Test::Class-&gt;runtests;
</pre>
<p>And when you run it:</p>

<pre> TEST_METHOD (C++) is not a valid regular expression: Search pattern \
 not terminated at (eval 17) line 1.
</pre> <h2>ORGANISING YOUR TEST CLASSES</h2>
<p>You can, of course, organise your test modules as you wish. My personal preferences is:</p>
<ul> <li>Name test classes with a suffix of &quot;::Test&quot; so the test class for the &quot;Foo::Bar&quot; module would be &quot;Foo::Bar::Test&quot;.</li> <li>Place all test classes in <i>t/lib</i>.</li>
</ul>
<p>The Test::Class::Load provides a simple mechanism for easily loading all of the test classes in a given set of directories.</p> <h2>A NOTE ON LOADING TEST CLASSES</h2>
<p>Due to its use of subroutine attributes Test::Class based modules must be loaded at compile rather than run time. This is because the :Test attribute is applied by a CHECK block.</p>
<p>This can be problematic if you want to dynamically load Test::Class modules. Basically while:</p>

<pre>  require $some_test_class;
</pre>
<p>will break, doing:</p>

<pre>  BEGIN { require $some_test_class }
</pre>
<p>will work just fine. For more information on CHECK blocks see &quot;BEGIN, CHECK, INIT and END&quot; in perlmod.</p>
<p>If you still can't arrange for your classes to be loaded at runtime, you could use an alternative mechanism for adding your tests:</p>

<pre>  # sub test_something : Test(3) {...}
  # becomes
  sub test_something {...}
  __PACKAGE__-&gt;add_testinfo('test_something', test =&gt; 3);
</pre>
<p>See the add_testinfo method for more details.</p>
<p>Additionally, if you've forgotten to enable warnings and have two test subs called the same thing, you will get the same error.</p> <h2>GENERAL FILTERING OF TESTS</h2>
<p>The use of $ENV{TEST_METHOD} to run just a subset of tests is useful, but sometimes it doesn't give the level of granularity that you desire. Another feature of this class is the ability to do filtering on other static criteria. In order to permit this, a generic filtering method is supported. This can be used by specifying coderefs to the 'add_filter' method of this class.</p>
<p>In determining which tests should be run, all filters that have previously been specified via the add_filter method will be run in-turn for each normal test method. If <b>any</b> of these filters return a false value, the method will not be executed, or included in the number of tests. Note that filters will only be run for normal test methods, they are ignored for startup, shutdown, setup, and teardown test methods.</p>
<p>Note that test filters are global, and will affect all tests in all classes, not just the one that they were defined in.</p>
<p>An example of this mechanism that mostly simulates the use of TEST_METHOD above is:</p>

<pre> package MyTests;
 use Test::More;
 use base qw( Test::Class );
 my $MYTEST_METHOD = qr/^t_not_filtered$/;
 my $filter = sub {
    my ( $test_class, $test_method ) = @_;
    return $test_method =~ $MYTEST_METHOD;
 }
 Test::Class-&gt;add_filter( $filter );
 sub t_filtered : Test( 1 ) {
    fail( &quot;filtered test run&quot; );
 }
 sub t_not_filtered : Test( 1 ) {
    pass( &quot;unfiltered test run&quot; );
 }
</pre> <h2>METHODS</h2> <h3>Creating and running tests</h3>
<dl> 
<dt><b>Test</b></dt> 
<dd> <pre>  # test methods
  sub method_name : Test { ... }
  sub method_name : Test(N) { ... }
  # setup methods
  sub method_name : Test(setup) { ... }
  sub method_name : Test(setup =&gt; N) { ... }
  # teardown methods
  sub method_name : Test(teardown) { ... }
  sub method_name : Test(teardown =&gt; N) { ... }
  # startup methods
  sub method_name : Test(startup) { ... }
  sub method_name : Test(startup =&gt; N) { ... }
  # shutdown methods
  sub method_name : Test(shutdown) { ... }
  sub method_name : Test(shutdown =&gt; N) { ... }
    </pre> <p>Marks a startup, setup, test, teardown or shutdown method. See <b>runtests()</b> for information on how to run methods declared with the &quot;Test&quot; attribute.</p> <p>N specifies the number of tests the method runs.</p> </dd>
</dl> <ul> <li>If N is an integer then the method should run exactly N tests.</li> <li>If N is an integer with a &quot;+&quot; prefix then the method is expected to call its &quot;SUPER::&quot; method and extend it by running N additional tests.</li> <li>If N is the string &quot;no_plan&quot; then the method can run an arbitrary number of tests.</li>
</ul> <p>If N is not specified it defaults to 1 for test methods, and 0 for startup, setup, teardown and shutdown methods.</p>
<p>You can change the number of tests that a method runs using <b>num_method_tests()</b> or <b>num_tests()</b>.</p> <dl> 
<dt><b>Tests</b></dt> 
<dd> <pre>  sub method_name : Tests { ... }
  sub method_name : Tests(N) { ... }
    </pre> <p>Acts just like the &quot;:Test&quot; attribute, except that if the number of tests is not specified it defaults to &quot;no_plan&quot;. So the following are equivalent:</p>  <pre>  sub silly1 :Test( no_plan ) { ok(1) foreach (1 .. rand 5) }
  sub silly2 :Tests           { ok(1) foreach (1 .. rand 5) }
    </pre> </dd> 
<dt><b>new</b></dt> 
<dd> <pre>  $Tests = CLASS-&gt;new(KEY =&gt; VAL ...)
  $Tests2 = $Tests-&gt;new(KEY =&gt; VAL ...)
    </pre> <p>Creates a new test object (blessed hashref) containing the specified key/value pairs.</p> <p>If called as an object method the existing object's key/value pairs are copied into the new object. Any key/value pairs passed to &quot;new&quot; override those in the original object if duplicates occur.</p> <p>Since the test object is passed to every test method as it runs, it is a convenient place to store test fixtures. For example:</p>  <pre>  sub make_fixture : Test(setup) {
      my $self = shift;
      $self-&gt;{object} = Object-&gt;new();
      $self-&gt;{dbh} = Mock::DBI-&gt;new(-type =&gt; normal);
  }
  sub test_open : Test {
      my $self = shift;
      my ($o, $dbh) = ($self-&gt;{object}, $self-&gt;{dbh});
      ok($o-&gt;open($dbh), &quot;opened ok&quot;);
  }
    </pre> <p>See <b>num_method_tests()</b> for an example of overriding &quot;new&quot;.</p> </dd> 
<dt><b>expected_tests</b></dt> 
<dd> <pre>  $n = $Tests-&gt;expected_tests
  $n = CLASS-&gt;expected_tests
  $n = $Tests-&gt;expected_tests(TEST, ...)
  $n = CLASS-&gt;expected_tests(TEST, ...)
    </pre> <p>Returns the total number of tests that <b>runtests()</b> will run on the specified class/object. This includes tests run by any setup and teardown methods.</p> <p>Will return &quot;no_plan&quot; if the exact number of tests is undetermined (i.e. if any setup, test or teardown method has an undetermined number of tests).</p> <p>The &quot;expected_tests&quot; of an object after <b>runtests()</b> has been executed will include any run time changes to the expected number of tests made by <b>num_tests()</b> or <b>num_method_tests()</b>.</p> <p>&quot;expected_tests&quot; can also take an optional list of test objects, test classes and integers. In this case the result is the total number of expected tests for all the test/object classes (including the one the method was applied to) plus any integer values.</p> <p>&quot;expected_tests&quot; is useful when you're integrating one or more test classes into a more traditional test script, for example:</p>  <pre>  use Test::More;
  use My::Test::Class;
  plan tests =&gt; My::Test::Class-&gt;expected_tests(+2);
  ok(whatever, 'a test');
  ok(whatever, 'another test');
  My::Test::Class-&gt;runtests;
    </pre> </dd> 
<dt><b>runtests</b></dt> 
<dd> <pre>  $allok = $Tests-&gt;runtests
  $allok = CLASS-&gt;runtests
  $allok = $Tests-&gt;runtests(TEST, ...)
  $allok = CLASS-&gt;runtests(TEST, ...)
    </pre> <p>&quot;runtests&quot; is used to run test classes. At its most basic doing:</p>  <pre>  $test-&gt;runtests
    </pre> <p>will run the test methods of the test object $test, unless &quot;$test-&gt;SKIP_CLASS&quot; returns a true value.</p> <p>Unless you have already specified a test plan using Test::Builder (or Test::More, et al) &quot;runtests&quot; will set the test plan just before the first method that runs a test is executed.</p> <p>If the environment variable &quot;TEST_VERBOSE&quot; is set &quot;runtests&quot; will display the name of each test method before it runs like this:</p>  <pre>  # My::Test::Class-&gt;my_test
  ok 1 - fribble
  # My::Test::Class-&gt;another_test
  ok 2 - bar
    </pre> <p>Just like <b>expected_tests()</b>, &quot;runtests&quot; can take an optional list of test object/classes and integers. All of the test object/classes are run. Any integers are added to the total number of tests shown in the test header output by &quot;runtests&quot;.</p> <p>For example, you can run all the tests in test classes A, B and C, plus one additional normal test by doing:</p>  <pre>    Test::Class-&gt;runtests(qw(A B C), +1);
    ok(1==1, 'non class test');
    </pre> <p>Finally, if you call &quot;runtests&quot; on a test class without any arguments it will run all of the test methods of that class, and all subclasses of that class. For example:</p>  <pre>  #! /usr/bin/perl
  # Test all the Foo stuff
  use Foo::Test;
  use Foo::Bar::Test;
  use Foo::Ni::Test;
  # run all the Foo*Test modules we just loaded
  Test::Class-&gt;runtests;
    </pre> </dd> 
<dt><b>SKIP_CLASS</b></dt> 
<dd> <pre>  $reason = CLASS-&gt;SKIP_CLASS;
  CLASS-&gt;SKIP_CLASS( $reason );
    </pre> <p>Determines whether the test class CLASS should run it's tests. If SKIP_CLASS returns a true value then <b>runtests()</b> will not run any of the test methods in CLASS.</p> <p>You can override the default on a class-by-class basis by supplying a new value to SKIP_CLASS. For example if you have an abstract base class that should not run just add the following to your module:</p>  <pre>  My::Abstract::Test-&gt;SKIP_CLASS( 1 );
    </pre> <p>This will not affect any sub-classes of &quot;My::Abstract::Test&quot; which will run as normal.</p> <p>If the true value returned by SKIP_CLASS is anything other than &quot;1&quot; then a skip test is output using this value as the skip message. For example:</p>  <pre>  My::Postgres::Test-&gt;SKIP_CLASS(
      $ENV{POSTGRES_HOME} ? 0 : '$POSTGRES_HOME needs to be set'
  );
    </pre> <p>will output something like this if &quot;POSTGRES_HOME&quot; is not set</p>  <pre>    ... other tests ...
    ok 123 # skip My::Postgres::Test  - $POSTGRES_HOME needs to be set
    ... more tests ...
    </pre> <p>You can also override SKIP_CLASS for a class hierarchy. For example, to prevent any subclasses of My::Postgres::Test running we could override SKIP_CLASS like this:</p>  <pre>  sub My::Postgres::Test::SKIP_CLASS {
      $ENV{POSTGRES_HOME} ? 0 : '$POSTGRES_HOME needs to be set'
  }
    </pre> </dd>
</dl> <h3>Fetching and setting a method's test number</h3>
<dl> 
<dt><b>num_method_tests</b></dt> 
<dd> <pre>  $n = $Tests-&gt;num_method_tests($method_name)
  $Tests-&gt;num_method_tests($method_name, $n)
  $n = CLASS-&gt;num_method_tests($method_name)
  CLASS-&gt;num_method_tests($method_name, $n)
    </pre> <p>Fetch or set the number of tests that the named method is expected to run.</p> <p>If the method has an undetermined number of tests then $n should be the string &quot;no_plan&quot;.</p> <p>If the method is extending the number of tests run by the method in a superclass then $n should have a &quot;+&quot; prefix.</p> <p>When called as a class method any change to the expected number of tests applies to all future test objects. Existing test objects are unaffected.</p> <p>When called as an object method any change to the expected number of tests applies to that object alone.</p> <p>&quot;num_method_tests&quot; is useful when you need to set the expected number of tests at object creation time, rather than at compile time.</p> <p>For example, the following test class will run a different number of tests depending on the number of objects supplied.</p>  <pre>  package Object::Test;
  use base qw(Test::Class);
  use Test::More;
  sub new {
      my $class = shift;
      my $self = $class-&gt;SUPER::new(@_);
      my $num_objects = @{$self-&gt;{objects}};
      $self-&gt;num_method_tests('test_objects', $num_objects);
      return($self);
  }
  sub test_objects : Tests {
    my $self = shift;
    ok($_-&gt;open, &quot;opened $_&quot;) foreach @{$self-&gt;{objects}};
  }
  ...
  # This runs two tests
  Object::Test-&gt;new(objects =&gt; [$o1, $o2]);
    </pre> <p>The advantage of setting the number of tests at object creation time, rather than using a test method without a plan, is that the number of expected tests can be determined before testing begins. This allows better diagnostics from <b>runtests()</b>, Test::Builder and Test::Harness.</p> <p>&quot;num_method_tests&quot; is a protected method and can only be called by subclasses of Test::Class. It fetches or sets the expected number of tests for the methods of the class it was <i>called in</i>, not the methods of the object/class it was <i>applied to</i>. This allows test classes that use &quot;num_method_tests&quot; to be subclassed easily.</p> <p>For example, consider the creation of a subclass of Object::Test that ensures that all the opened objects are read-only:</p>  <pre>  package Special::Object::Test;
  use base qw(Object::Test);
  use Test::More;
  sub test_objects : Test(+1) {
      my $self = shift;
      $self-&gt;SUPER::test_objects;
      my @bad_objects = grep {! $_-&gt;read_only} (@{$self-&gt;{objects}});
      ok(@bad_objects == 0, &quot;all objects read only&quot;);
  }
  ...
  # This runs three tests
  Special::Object::Test-&gt;new(objects =&gt; [$o1, $o2]);
    </pre> <p>Since the call to &quot;num_method_tests&quot; in Object::Test only affects the &quot;test_objects&quot; of Object::Test, the above works as you would expect.</p> </dd> 
<dt><b>num_tests</b></dt> 
<dd> <pre>  $n = $Tests-&gt;num_tests
  $Tests-&gt;num_tests($n)
  $n = CLASS-&gt;num_tests
  CLASS-&gt;num_tests($n)
    </pre> <p>Set or return the number of expected tests associated with the currently running test method. This is the same as calling <b>num_method_tests()</b> with a method name of <b>current_method()</b>.</p> <p>For example:</p>  <pre>  sub txt_files_readable : Tests {
      my $self = shift;
      my @files = &lt;*.txt&gt;;
      $self-&gt;num_tests(scalar(@files));
      ok(-r $_, &quot;$_ readable&quot;) foreach (@files);
  }
    </pre> <p>Setting the number of expected tests at run time, rather than just having a &quot;no_plan&quot; test method, allows <b>runtests()</b> to display appropriate diagnostic messages if the method runs a different number of tests.</p> </dd>
</dl> <h3>Support methods</h3>
<dl> 
<dt><b>builder</b></dt> 
<dd> <pre>  $Tests-&gt;builder
    </pre> <p>Returns the underlying Test::Builder object that Test::Class uses. For example:</p>  <pre>  sub test_close : Test {
      my $self = shift;
      my ($o, $dbh) = ($self-&gt;{object}, $self-&gt;{dbh});
      $self-&gt;builder-&gt;ok($o-&gt;close($dbh), &quot;closed ok&quot;);
  }
    </pre> </dd> 
<dt><b>current_method</b></dt> 
<dd> <pre>  $method_name = $Tests-&gt;current_method
  $method_name = CLASS-&gt;current_method
    </pre> <p>Returns the name of the test method currently being executed by <b>runtests()</b>, or &quot;undef&quot; if <b>runtests()</b> has not been called.</p> <p>The method name is also available in the setup and teardown methods that run before and after the test method. This can be useful in producing diagnostic messages, for example:</p>  <pre>  sub test_invarient : Test(teardown =&gt; 1) {
      my $self = shift;
      my $m = $self-&gt;current_method;
      ok($self-&gt;invarient_ok, &quot;class okay after $m&quot;);
  }
    </pre> </dd> 
<dt><b>BAILOUT</b></dt> 
<dd> <pre>  $Tests-&gt;BAILOUT($reason)
  CLASS-&gt;BAILOUT($reason)
    </pre> <p>Things are going so badly all testing should terminate, including running any additional test scripts invoked by Test::Harness. This is exactly the same as doing:</p>  <pre>  $self-&gt;builder-&gt;BAILOUT
    </pre> <p>See &quot;BAILOUT&quot; in Test::Builder for details. Any teardown and shutdown methods are <i>not</i> run.</p> </dd> 
<dt><b>FAIL_ALL</b></dt> 
<dd> <pre>  $Tests-&gt;FAIL_ALL($reason)
  CLASS-&gt;FAIL_ALL($reason)
    </pre> <p>Things are going so badly all the remaining tests in the current script should fail. Exits immediately with the number of tests failed, or 254 if more than 254 tests were run. Any teardown methods are <i>not</i> run.</p> <p>This does not affect the running of any other test scripts invoked by Test::Harness.</p> <p>For example, if all your tests rely on the ability to create objects then you might want something like this as an early test:</p>  <pre>  sub _test_new : Test(3) {
      my $self = shift;
      isa_ok(Object-&gt;new, &quot;Object&quot;)
          || $self-&gt;FAIL_ALL('cannot create Objects');
      ...
  }
    </pre> </dd> 
<dt><b>SKIP_ALL</b></dt> 
<dd> <pre>  $Tests-&gt;SKIP_ALL($reason)
  CLASS-&gt;SKIP_ALL($reason)
    </pre> <p>Things are going so badly all the remaining tests in the current script should be skipped. Exits immediately with 0 - teardown methods are <i>not</i> run.</p> <p>This does not affect the running of any other test scripts invoked by Test::Harness.</p> <p>For example, if you had a test script that only applied to the darwin OS you could write:</p>  <pre>  sub _darwin_only : Test(setup) {
      my $self = shift;
      $self-&gt;SKIP_ALL(&quot;darwin only&quot;) unless $^O eq &quot;darwin&quot;;
  }
    </pre> </dd> 
<dt><b>add_testinfo</b></dt> 
<dd> <pre>  CLASS-&gt;add_testinfo($name, $type, $num_tests)
    </pre> <p>Chiefly for use by libraries like Test::Class::Sugar, which can't use the &quot;:Test(...)&quot; interfaces make test methods. &quot;add_testinfo&quot; informs the class about a test method that has been defined without a &quot;Test&quot;, &quot;Tests&quot; or other attribute.</p> <p>$name is the name of the method, $type must be one of &quot;startup&quot;, &quot;setup&quot;, &quot;test&quot;, &quot;teardown&quot; or &quot;shutdown&quot;, and $num_tests has the same meaning as &quot;N&quot; in the description of the Test attribute.</p> </dd> 
<dt><b>add_filter</b></dt> 
<dd> <pre>    CLASS-&gt;add_filter($filter_coderef);
    </pre> <p>Adds a filtering coderef. Each filter is passed a test class and method name and returns a boolean. All filters are applied globally in the order they were added. If any filter returns false the test method is not run or included in the number of tests.</p> <p>Note that filters will only be run for normal test methods, they are ignored for startup, shutdown, setup, and teardown test methods.</p> <p>See the section on the &quot;GENERAL FILTERING OF TESTS&quot; for more information.</p> </dd> 
<dt><b>fail_if_returned_early</b></dt> 
<dd>Controls what happens if a method returns before it has run all of its tests. It is called with no arguments in boolean context; if it returns true, then the missing tests fail, otherwise, they skip. See &quot;Returning Early&quot; and &quot;Skipped Tests&quot;.</dd> 
<dt><b>fail_if_returned_late</b></dt> 
<dd>Controls what happens if a method returns after running too many tests. It is called with no arguments in boolean context; if it returns true, then the extra tests trigger a failure test. See &quot;Returning Late&quot; and &quot;Skipped Tests&quot;.</dd>
</dl> <h2>HELP FOR CONFUSED JUNIT USERS</h2>
<p>This section is for people who have used JUnit (or similar) and are confused because they don't see the TestCase/Suite/Runner class framework they were expecting. Here we take each of the major classes in JUnit and compare them with their equivalent Perl testing modules.</p>
<dl> 
<dt><b>Class Assert</b></dt> 
<dd>The test assertions provided by Assert correspond to the test functions provided by the Test::Builder based modules (Test::More, Test::Exception, Test::Differences, etc.) <p>Unlike JUnit the test functions supplied by Test::More et al do <i>not</i> throw exceptions on failure. They just report the failure to STDOUT where it is collected by Test::Harness. This means that where you have</p>  <pre>  sub foo : Test(2) {
      ok($foo-&gt;method1);
      ok($foo-&gt;method2);
  }
    </pre> <p>The second test <i>will</i> run if the first one fails. You can emulate the JUnit way of doing it by throwing an explicit exception on test failure:</p>  <pre>  sub foo : Test(2) {
      ok($foo-&gt;method1) or die &quot;method1 failed&quot;;
      ok($foo-&gt;method2);
  }
    </pre> <p>The exception will be caught by Test::Class and the other test automatically failed.</p> </dd> 
<dt><b>Class TestCase</b></dt> 
<dd>Test::Class corresponds to TestCase in JUnit. <p>In Test::Class setup, test and teardown methods are marked explicitly using the Test attribute. Since we need to know the total number of tests to provide a test plan for Test::Harness, we also state how many tests each method runs.</p> <p>Unlike JUnit you can have multiple setup/teardown methods in a class.</p> </dd> 
<dt><b>Class TestSuite</b></dt> 
<dd>Test::Class also does the work that would be done by TestSuite in JUnit. <p>Since the methods are marked with attributes, Test::Class knows what is and isn't a test method. This allows it to run all the test methods without having the developer create a suite manually, or use reflection to dynamically determine the test methods by name. See the <b>runtests()</b> method for more details.</p> <p>The running order of the test methods is fixed in Test::Class. Methods are executed in alphabetical order.</p> <p>To run individual test methods, see &quot;RUNNING INDIVIDUAL TESTS&quot;.</p> </dd> 
<dt><b>Class TestRunner</b></dt> 
<dd>Test::Harness does the work of the TestRunner in JUnit. It collects the test results (sent to STDOUT) and collates the results. <p>Unlike JUnit there is no distinction made by Test::Harness between errors and failures. However, it does support skipped and todo test - which JUnit does not.</p> <p>If you want to write your own test runners you should look at Test::Harness::Straps.</p> </dd>
</dl> <h2>OTHER MODULES FOR XUNIT TESTING IN PERL</h2>
<p>In addition to Test::Class there are two other distributions for xUnit testing in perl. Both have a longer history than Test::Class and might be more suitable for your needs.</p>
<p>I am biased since I wrote Test::Class - so please read the following with appropriate levels of scepticism. If you think I have misrepresented the modules please let me know.</p>
<dl> 
<dt><b>Test::SimpleUnit</b></dt> 
<dd>A very simple unit testing framework. If you are looking for a lightweight single module solution this might be for you. <p>The advantage of Test::SimpleUnit is that it is simple! Just one module with a smallish API to learn.</p> <p>Of course this is also the disadvantage.</p> <p>It's not class based so you cannot create testing classes to reuse and extend.</p> <p>It doesn't use Test::Builder so it's difficult to extend or integrate with other testing modules. If you are already familiar with Test::Builder, Test::More and friends you will have to learn a new test assertion API. It does not support todo tests.</p> </dd> 
<dt><b>Test::Unit</b></dt> 
<dd>Test::Unit is a port of JUnit &lt;http://www.junit.org/&gt; into perl. If you have used JUnit then the Test::Unit framework should be very familiar. <p>It is class based so you can easily reuse your test classes and extend by subclassing. You get a nice flexible framework you can tweak to your heart's content. If you can run Tk you also get a graphical test runner.</p> <p>However, Test::Unit is not based on Test::Builder. You cannot easily move Test::Builder based test functions into Test::Unit based classes. You have to learn another test assertion API.</p> <p>Test::Unit implements it's own testing framework separate from Test::Harness. You can retrofit *.t scripts as unit tests, and output test results in the format that Test::Harness expects, but things like todo tests and skipping tests are not supported.</p> </dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through GitHub issues &lt;https://github.com/szabgab/test-class/issues&gt;</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#perl-qa&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#perl-qa&gt;.</p> <h2>TO DO</h2>
<p>If you think this module should do something that it doesn't (or does something that it shouldn't) please let me know.</p>
<p>You can see an old to do list at &lt;http://adrianh.tadalist.com/lists/public/4798&gt;, with an RSS feed of changes at &lt;http://adrianh.tadalist.com/lists/feed_public/4798&gt;.</p> <h2>ACKNOWLEDGMENTS</h2>
<p>This is yet another implementation of the ideas from Kent Beck's Testing Framework paper &lt;http://www.xprogramming.com/testfram.htm&gt;.</p>
<p>Thanks to Adam Kennedy, agianni, Alexander D'Archangel, Andrew Grangaard, Apocalypse, Ask Bjorn Hansen, Chris Dolan, Chris Williams, Corion, Cosimo Streppone, Daniel Berger, Dave Evans, Dave O'Neill, David Cantrell, David Wheeler, Diab Jerius, Emil Jansson, Gunnar Wolf, Hai Pham, Hynek, imacat, Jeff Deifik, Jim Brandt, Jochen Stenzel, Johan Lindstrom, John West, Jonathan R. Warden, Joshua ben Jore, Jost Krieger, Ken Fox, Kenichi Ishigaki Lee Goddard, Mark Morgan, Mark Reynolds, Mark Stosberg, Martin Ferrari, Mathieu Sauve-Frankel, Matt Trout, Matt Williamson, Michael G Schwern, Murat Uenalan, Naveed Massjouni, Nicholas Clark, Ovid, Piers Cawley, Rob Kinyon, Sam Raymer, Scott Lanning, Sebastien Aperghis-Tramoni, Steve Kirkup, Stray Toaster, Ted Carnahan, Terrence Brannon, Todd W, Tom Metro, Tony Bowden, Tony Edwardson, William McKee, various anonymous folk and all the fine people on perl-qa for their feedback, patches, suggestions and nagging.</p>
<p>This module wouldn't be possible without the excellent Test::Builder. Thanks to chromatic and Michael G Schwern for creating such a useful module.</p> <h2>AUTHORS</h2>
<p>Adrian Howard &lt;adrianh@quietstars.com&gt;, Curtis &quot;Ovid&quot; Poe, &lt;ovid at cpan.org&gt;, Mark Morgan &lt;makk384@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Test::Class::Load</dt> 
<dd>Simple way to load &quot;Test::Class&quot; classes automatically.</dd> 
<dt>Test::Class::Most</dt> 
<dd>Test::Class with additional conveniences to reduce need for some boilerplate code. Also makes Test::Most testing functions available.</dd> 
<dt>Test::Class::Moose</dt> 
<dd>Testing framework allows you to write your tests in Moose and test Moose and non-Moose code. It offers reporting, extensibility, test inheritance, parallel testing and more.</dd> 
<dt>Perl Testing: A Developer's Notebook by Ian Langworth and chromatic</dt> 
<dd>Chapter 8 covers using Test::Class.</dd> 
<dt>Advanced Perl Programming, second edition by Simon Cozens</dt> 
<dd>Chapter 8 has a few pages on using Test::Class.</dd> 
<dt>The Perl Journal, April 2003</dt> 
<dd>Includes the article &quot;Test-Driven Development in Perl&quot; by Piers Cawley that uses Test::Class.</dd> 
<dt>Test::Class Tutorial series written by Curtis &quot;Ovid&quot; Poe</dt> 

</dl> <ul> <li>Organizing Test Suites with Test::Class &lt;http://www.modernperlbooks.com/mt/2009/03/organizing-test-suites-with-testclass.html&gt;</li> <li>Reusing Test Code with Test::Class &lt;http://www.modernperlbooks.com/mt/2009/03/reusing-test-code-with-testclass.html&gt;</li> <li>Making Your Testing Life Easier &lt;http://www.modernperlbooks.com/mt/2009/03/making-your-testing-life-easier.html&gt;</li> <li>Using Test Control Methods with Test::Class &lt;http://www.modernperlbooks.com/mt/2009/03/using-test-control-methods-with-testclass.html&gt;</li> <li>Working with Test::Class Test Suites &lt;http://www.modernperlbooks.com/mt/2009/03/working-with-testclass-test-suites.html&gt;</li>
</ul> 
<dl> 
<dt>Test::Builder</dt> 
<dd>Support module for building test libraries.</dd> 
<dt>Test::Simple &amp; Test::More</dt> 
<dd>Basic utilities for writing tests.</dd> 
<dt>&lt;https://qa.perl.org/test-modules.html&gt;</dt> 
<dd>Overview of some of the many testing modules available on CPAN.</dd> 
<dt>Test::Object</dt> 
<dd>Another approach to object oriented testing.</dd> 
<dt>Test::Group and Test::Block</dt> 
<dd>Alternatives to grouping sets of tests together.</dd>
</dl>
<p>The following modules use Test::Class as part of their test suite. You might want to look at them for usage examples:</p>

<p>App-GitGot, Aspect, Bricolage (&lt;http://www.bricolage.cc/&gt;), CHI, Cinnamon, Class::StorageFactory, CGI::Application::Search, DBIx::Romani, Xmldoom, Object::Relational, File::Random, Geography::JapanesePrefectures, Google::Adwords, Merge::HashRef, PerlBuildSystem, Ubic, Pixie, Yahoo::Marketing, and XUL-Node</p>
<p>The following modules are not based on Test::Builder, but may be of interest as alternatives to Test::Class.</p>
<dl> 
<dt>Test::Unit</dt> 
<dd>Perl unit testing framework closely modeled on JUnit.</dd> 
<dt>Test::SimpleUnit</dt> 
<dd>A very simple unit testing framework.</dd>
</dl> <h2>LICENCE</h2>
<p>Copyright 2002-2010 Adrian Howard, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

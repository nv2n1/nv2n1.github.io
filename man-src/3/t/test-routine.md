---
title: "Test::Routine(3)"
name: "test-routine"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-routine/"
description: "Test::Routine – composable units of assertion"
---

<p>Test::Routine – composable units of assertion</p> <h2>VERSION</h2>
<p>version 0.032</p> <h2>SYNOPSIS</h2>
<pre><code>  # mytest.t
  use Test::More;
  use Test::Routine;
  use Test::Routine::Util;
  has fixture =&gt; (
    is   =&gt; 'ro',
    lazy =&gt; 1,
    clearer =&gt; 'reset_fixture',
    default =&gt; sub { ...expensive setup... },
  );
  test "we can use our fixture to do stuff" =&gt; sub {
    my ($self) = @_;
    $self-&gt;reset_fixture; # this test requires a fresh one
    ok( $self-&gt;fixture-&gt;do_things, "do_things returns true");
    ok( ! $self-&gt;fixture-&gt;no_op,   "no_op returns false");
    for my $item ($self-&gt;fixture-&gt;contents) {
      isa_ok($item, 'Fixture::Entry');
    }
  };
  test "fixture was recycled" =&gt; sub {
    my ($self) = @_;
    my $fixture = $self-&gt;fixture; # we don't expect a fresh one
    is( $self-&gt;fixture-&gt;things_done, 1, "we have done one thing already");
  };
  run_me;
  done_testing;</code></pre><h2>DESCRIPTION</h2>
<p>Test::Routine is a very simple framework for writing your tests as composable units of assertion. In other words: roles.</p>
<p>For a walkthrough of tests written with Test::Routine, see Test::Routine::Manual::Demo.</p>
<p>Test::Routine is similar to Test::Class in some ways. These similarities are largely superficial, but the idea of &quot;tests bound together in reusable units&quot; is a useful one to understand when coming to Test::Routine. If you are already familiar with Test::Class, it is the differences rather than the similarities that will be more important to understand. If you are not familiar with Test::Class, there is no need to understand it prior to using Test::Routine.</p>
<p>On the other hand, an understanding of the basics of Moose is absolutely essential. Test::Routine composes tests from Moose classes, roles, and attributes. Without an understanding of those, you will not be able to use Test::Routine. The Moose::Manual is an excellent resource for learning Moose, and has links to other online tutorials and documentation.</p> <h3>The Concepts</h3> <h3>The Basics of Using Test::Routine</h3>
<p>There actually isn't much to Test::Routine <i>other</i> than the basics. It does not provide many complex features, instead delegating almost everything to the Moose object system.</p>
<p><i>Writing Tests</i></p>
<p>To write a set of tests (a test routine, which is a role), you add &quot;use Test::Routine;&quot; to your package. &quot;main&quot; is an acceptable target for turning into a test routine, meaning that you may use Test::Routine in your <i>*.t</i> files in your distribution.</p>
<p>&quot;use&quot;-ing Test::Routine will turn your package into a role that composes Test::Routine::Common, and will give you the &quot;test&quot; declarator for adding tests to your routine. Test::Routine::Common adds the &quot;run_test&quot; method that will be called to run each test.</p>
<p>The &quot;test&quot; declarator is very simple, and will generally be called like this:</p>

<pre>  test $NAME_OF_TEST =&gt; sub {
    my ($self) = @_;
    is($self-&gt;foo, 123, &quot;we got the foo we expected&quot;);
    ...
    ...
  };
</pre>
<p>This defines a test with a given name, which will be invoked like a method on the test object (described below). Tests are ordered by declaration within the file, but when multiple test routines are run in a single test, the ordering of the routines is <b>undefined</b>.</p>
<p>&quot;test&quot; may also be given a different name for the installed method and the test description. This isn't usually needed, but can make things clearer when referring to tests as methods:</p>

<pre>  test $NAME_OF_TEST_METHOD =&gt; { description =&gt; $TEST_DESCRIPTION } =&gt; sub {
    ...
  }
</pre>
<p>Each test will be run by the &quot;run_test&quot; method. To add setup or teardown behavior, advice (method modifiers) may be attached to that method. For example, to call an attribute clearer before each test, you could add:</p>

<pre>  before run_test =&gt; sub {
    my ($self) = @_;
    $self-&gt;clear_some_attribute;
  };
</pre>
<p><i>Running Tests</i></p>
<p>To run tests, you will need to use Test::Routine::Util, which will provide two functions for running tests: &quot;run_tests&quot; and &quot;run_me&quot;. The former is given a set of packages to compose and run as tests. The latter runs the caller, assuming it to be a test routine.</p>
<p>&quot;run_tests&quot; can be called in several ways:</p>

<pre>  run_tests( $desc, $object );
  run_tests( $desc, \@packages, $arg );
  run_tests( $desc, $package, $arg );  # equivalent to ($desc, [$pkg], $arg)
</pre>
<p>In the first case, the object is assumed to be a fully formed, testable object. In other words, you have already created a class that composes test routines and have built an instance of it.</p>
<p>In the other cases, &quot;run_tests&quot; will produce an instance for you. It divides the given packages into classes and roles. If more than one class was given, an exception is thrown. A new class is created subclassing the given class and applying the given roles. If no class was in the list, Moose::Object is used. The new class's &quot;new&quot; is called with the given $arg (if any).</p>
<p>The composition mechanism makes it easy to run a test routine without first writing a class to which to apply it. This is what makes it possible to write your test routine in the &quot;main&quot; package and run it directly from your <i>*.t</i> file. The following is a valid, trivial use of Test::Routine:</p>

<pre>  use Test::More;
  use Test::Routine;
  use Test::Routine::Util;
  test demo_test =&gt; sub { pass(&quot;everything is okay&quot;) };
  run_tests('our tests', 'main');
  done_testing;
</pre>
<p>In this circumstance, though, you'd probably use &quot;run_me&quot;, which runs the tests in the caller. You'd just replace the &quot;run_tests&quot; line with &quot;run_me;&quot;. A description for the run may be supplied, if you like.</p>
<p>Each call to &quot;run_me&quot; or &quot;run_tests&quot; generates a new instance, and you can call them as many times, with as many different arguments, as you like. Since Test::Routine can't know how many times you'll call different test routines, you are responsible for calling &quot;done_testing&quot; when you're done testing.</p>
<p>Running individual tests</p>
<p>If you only want to run a subset of the tests, you can set the &quot;TEST_METHOD&quot; environment variable to a regular expression that matches the names of the tests you want to run.</p>
<p>For example, to run just the test named &quot;customer profile&quot; in the &quot;MyTests&quot; class.</p>

<pre>  use Test::More;
  use Test::Routine::Util;
  $ENV{TEST_METHOD} = 'customer profile';
  run_tests('one test', 'MyTests');
  done_testing;
</pre>
<p>To run all tests with &quot;customer&quot; in the name:</p>

<pre>  use Test::More;
  use Test::Routine::Util;
  $ENV{TEST_METHOD}= '.*customer.*';
  run_tests('some tests', 'MyTests');
  done_testing;
</pre>
<p>If you specify an invalid regular expression, your tests will not be run:</p>

<pre>  use Test::More;
  use Test::Routine::Util
  $ENV{TEST_METHOD} = 'C++'
  run_tests('invalid', 'MyTests');
  done_testing;
</pre>
<p>When you run it:</p>

<pre>      1..0
      # No tests run!
  not ok 1 - No tests run for subtest &quot;invalid&quot;
</pre> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Alex White &lt;VVu@geekfarm.org&gt;</li> <li>Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</li> <li>gregor herrmann &lt;gregoa@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Matthew Horsfall &lt;wolfsage@gmail.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Yanick Champoux &lt;yanick@babyl.dyndns.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

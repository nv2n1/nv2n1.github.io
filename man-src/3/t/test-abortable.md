---
title: "Test::Abortable(3)"
name: "test-abortable"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-abortable/"
description: "Test::Abortable – subtests that you can die your way out of ... but survive"
---

<p>Test::Abortable – subtests that you can die your way out of ... but survive</p> <h2>VERSION</h2>
<p>version 0.003</p> <h2>OVERVIEW</h2>
<p>Test::Abortable provides a simple system for catching some exceptions and turning them into test events. For example, consider the code below:</p>

<pre>  use Test::More;
  use Test::Abortable;
  use My::API; # code under test
  my $API = My::API-&gt;client;
  subtest &quot;collection distinction&quot; =&gt; sub {
    my $result = $API-&gt;do_first_thing;
    is($result-&gt;documents-&gt;first-&gt;title,  &quot;The Best Thing&quot;);
    isnt($result-&gt;documents-&gt;last-&gt;title, &quot;The Best Thing&quot;);
  };
  subtest &quot;document transcendence&quot;   =&gt; sub { ... };
  subtest &quot;semiotic multiplexing&quot;    =&gt; sub { ... };
  subtest &quot;homoiousios type vectors&quot; =&gt; sub { ... };
  done_testing;
</pre>
<p>In this code, &quot;$result-&gt;documents&quot; is a collection. It has a &quot;first&quot; method that will throw an exception if the collection is empty. If that happens in our code, our test program will die and most of the other subtests won't run. We'd rather that we only abort the <i>subtest</i>. We could do that in a bunch of ways, like adding:</p>

<pre>  return fail(&quot;no documents in response&quot;) if $result-&gt;documents-&gt;is_empty;
</pre>
<p>...but this becomes less practical as the number of places that might throw these kinds of exceptions grows. To minimize code that boils down to &quot;and then stop unless it makes sense to go on,&quot; Test::Abortable provides a means to communicate, via exceptions, that the running subtest should be aborted, possibly with some test output, and that the program should then continue.</p>
<p>Test::Abortable exports a &quot;subtest&quot; routine that behaves like the one in Test::More but will handle and recover from abortable exceptions (defined below). It also exports &quot;testeval&quot;, which behaves like a block eval that only catches abortable exceptions.</p>
<p>For an exception to be &quot;abortable,&quot; in this sense, it must respond to a &quot;as_test_abort_events&quot; method. This method must return an arrayref of arrayrefs that describe the Test2 events to emit when the exception is caught. For example, the exception thrown by our sample code above might have a &quot;as_test_abort_events&quot; method that returns:</p>

<pre>  [
    [ Ok =&gt; (pass =&gt; 0, name =&gt; &quot;-&gt;first called on empty collection&quot;) ],
  ]
</pre>
<p>It's permissible to have passing Ok events, or only Diag events, or multiple events, or none — although providing none might lead to some serious confusion.</p>
<p>Right now, any exception that provides this method will be honored. In the future, a facility for only allowing abortable exceptions of a given class may be added.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>FUNCTIONS</h2> <h3>subtest</h3>
<pre>  subtest &quot;do some stuff&quot; =&gt; sub {
    do_things;
    do_stuff;
    do_actions;
  };
</pre>
<p>This routine looks just like Test::More's &quot;subtest&quot; and acts just like it, too, with one difference: the code item passed in is executed in a block &quot;eval&quot; and any exception thrown is checked for &quot;as_test_abort_events&quot;. If there's no exception, it returns normally. If there's an abortable exception, the events are sent to the test hub and the subtest finishes normally. If there's a non-abortable exception, it is rethrown.</p> <h3>testeval</h3>
<pre>  my $result = testeval {
    my $x = get_the_x;
    my $y = acquire_y;
    return $x * $y;
  };
</pre>
<p>&quot;testeval&quot; behaves like &quot;eval&quot;, but only catches abortable exceptions. If the code passed to &quot;testeval&quot; throws an abortable exception &quot;testeval&quot; will return false and put the exception into $@. Other exceptions are propagated.</p> <h2>EXCEPTION IMPLEMENTATIONS</h2>
<p>You don't need to use an exception class provided by Test::Abortable to build abortable exceptions. This is by design. In fact, Test::Abortable doesn't ship with any abortable exception classes at all. You should just add a &quot;as_test_abort_events&quot; where it's useful and appropriate.</p>
<p>Here are two possible simple implementations of trivial abortable exception classes. First, using plain old vanilla objects:</p>

<pre>  package Abort::Test {
    sub as_test_abort_events ($self) {
      return [ [ Ok =&gt; (pass =&gt; 0, name =&gt; $self-&gt;{message}) ] ];
    }
  }
  sub abort ($message) { die bless { message =&gt; $message }, 'Abort::Test' }
</pre>
<p>This works, but if those exceptions ever get caught somewhere else, you'll be in a bunch of pain because they've got no stack trace, no stringification behavior, and so on. For a more robust but still tiny implementation, you might consider failures:</p>

<pre>  use failures 'testabort';
  sub failure::testabort::as_test_abort_events ($self) {
    return [ [ Ok =&gt; (pass =&gt; 0, name =&gt; $self-&gt;msg) ] ];
  }
</pre>
<p>For whatever it's worth, the author's intent is to add &quot;as_test_abort_events&quot; methods to his code through the use of application-specific Moose roles,</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "Test::Fatal(3)"
name: "test-fatal"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-fatal/"
description: "Test::Fatal – incredibly simple helpers for testing code with exceptions"
---

<p>Test::Fatal – incredibly simple helpers for testing code with exceptions</p> <h2>VERSION</h2>
<p>version 0.018</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More;
  use Test::Fatal;
  use System::Under::Test qw(might_die);
  is(
    exception { might_die; },
    undef,
    "the code lived",
  );
  like(
    exception { might_die; },
    qr/turns out it died/,
    "the code died as expected",
  );
  isa_ok(
    exception { might_die; },
    'Exception::Whatever',
    'the thrown exception',
  );</code></pre><h2>DESCRIPTION</h2>
<p>Test::Fatal is an alternative to the popular Test::Exception. It does much less, but should allow greater flexibility in testing exception-throwing code with about the same amount of typing.</p>
<p>It exports one routine by default: &quot;exception&quot;.</p>
<p><b>Achtung!</b> &quot;exception&quot; intentionally does not manipulate the call stack. User-written test functions that use &quot;exception&quot; must be careful to avoid false positives if exceptions use stack traces that show arguments. For a more magical approach involving globally overriding &quot;caller&quot;, see Test::Exception.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>FUNCTIONS</h2> <h3>exception</h3>
<pre>  my $exception = exception { ... };
</pre>
<p>&quot;exception&quot; takes a bare block of code and returns the exception thrown by that block. If no exception was thrown, it returns undef.</p>
<p><b>Achtung!</b> If the block results in an <i>unblessed false</i> exception, such as 0 or the empty string, Test::Fatal itself will die. Since either of these cases indicates a serious problem with the system under testing, this behavior is considered a <i>feature</i>. Note that this issue is only known to occur on perls before 5.14.</p>
<p>Exercise caution if you must test for these conditions: wrapping &quot;exception { ... }&quot; in an ok() block will not give you the result you need, so make sure you use is() instead. You can also directly use Try::Tiny's try/catch mechanism, the underlying exception handling system of Test::Fatal.</p>
<p>Note that there is no TAP assert being performed. In other words, no &quot;ok&quot; or &quot;not ok&quot; line is emitted. It's up to you to use the rest of &quot;exception&quot; in an existing test like &quot;ok&quot;, &quot;isa_ok&quot;, &quot;is&quot;, et cetera. Or you may wish to use the &quot;dies_ok&quot; and &quot;lives_ok&quot; wrappers, which do provide TAP output.</p>
<p>&quot;exception&quot; does <i>not</i> alter the stack presented to the called block, meaning that if the exception returned has a stack trace, it will include some frames between the code calling &quot;exception&quot; and the thing throwing the exception. This is considered a <i>feature</i> because it avoids the occasionally twitchy &quot;Sub::Uplevel&quot; mechanism.</p>
<p><b>Achtung!</b> This is not a great idea:</p>

<pre>  sub exception_like(&amp;$;$) {
      my ($code, $pattern, $name) = @_;
      like( &amp;exception($code), $pattern, $name );
  }
  exception_like(sub { }, qr/foo/, 'foo appears in the exception');
</pre>
<p>If the code in the &quot;...&quot; is going to throw a stack trace with the arguments to each subroutine in its call stack (for example via &quot;Carp::confess&quot;, the test name, &quot;foo appears in the exception&quot; will itself be matched by the regex. Instead, write this:</p>

<pre>  like( exception { ... }, qr/foo/, 'foo appears in the exception' );
</pre>
<p>If you really want a test function that passes the test name, wrap the arguments in an array reference to hide the literal text from a stack trace:</p>

<pre>  sub exception_like(&amp;$) {
      my ($code, $args) = @_;
      my ($pattern, $name) = @$args;
      like( &amp;exception($code), $pattern, $name );
  }
  exception_like(sub { }, [ qr/foo/, 'foo appears in the exception' ] );
</pre>
<p>To aid in avoiding the problem where the pattern is seen in the exception because of the call stack, $Carp::MaxArgNums is locally set to -1 when the code block is called. If you really don't want that, set it back to whatever value you like at the beginning of the code block. Obviously, this solution doens't affect all possible ways that args of subroutines in the call stack might taint the test. The intention here is to prevent some false passes from people who didn't read the documentation. Your punishment for reading it is that you must consider whether to do anything about this.</p>
<p><b>Achtung</b>: One final bad idea:</p>

<pre>  isnt( exception { ... }, undef, &quot;my code died!&quot;);
</pre>
<p>It's true that this tests that your code died, but you should really test that it died <i>for the right reason</i>. For example, if you make an unrelated mistake in the block, like using the wrong dereference, your test will pass even though the code to be tested isn't really run at all. If you're expecting an inspectable exception with an identifier or class, test that. If you're expecting a string exception, consider using &quot;like&quot;.</p> <h3>success</h3>
<pre>  try {
    should_live;
  } catch {
    fail(&quot;boo, we died&quot;);
  } success {
    pass(&quot;hooray, we lived&quot;);
  };
</pre>
<p>&quot;success&quot;, exported only by request, is a Try::Tiny helper with semantics identical to &quot;finally&quot;, but the body of the block will only be run if the &quot;try&quot; block ran without error.</p>
<p>Although almost any needed exception tests can be performed with &quot;exception&quot;, success blocks may sometimes help organize complex testing.</p> <h3>dies_ok</h3> <h3>lives_ok</h3>
<p>Exported only by request, these two functions run a given block of code, and provide TAP output indicating if it did, or did not throw an exception. These provide an easy upgrade path for replacing existing unit tests based on &quot;Test::Exception&quot;.</p>
<p>RJBS does not suggest using this except as a convenience while porting tests to use Test::Fatal's &quot;exception&quot; routine.</p>

<pre>  use Test::More tests =&gt; 2;
  use Test::Fatal qw(dies_ok lives_ok);
  dies_ok { die &quot;I failed&quot; } 'code that fails';
  lives_ok { return &quot;I'm still alive&quot; } 'code that does not fail';
</pre> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Joel Bernstein &lt;joel@fysh.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

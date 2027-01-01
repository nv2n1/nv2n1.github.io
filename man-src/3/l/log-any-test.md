---
title: "Log::Any::Test(3)"
name: "log-any-test"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-any-test/"
description: "Log::Any::Test – Test what you're logging with Log::Any"
---

<p>Log::Any::Test – Test what you're logging with Log::Any</p> <h2>VERSION</h2>
<p>version 1.720</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::More;
    use Log::Any::Test;    # should appear before 'use Log::Any'!
    use Log::Any qw($log);
    # ...
    # call something that logs using Log::Any
    # ...
    # now test to make sure you logged the right things
    $log-&gt;contains_ok(qr/good log message/, "good message was logged");
    $log-&gt;does_not_contain_ok(qr/unexpected log message/, "unexpected message was not logged");
    $log-&gt;empty_ok("no more logs");
    # or
    my $msgs = $log-&gt;msgs;
    cmp_deeply($msgs, [{message =&gt; 'msg1', level =&gt; 'debug'}, ...]);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Log::Any::Test&quot; is a simple module that allows you to test what has been logged with Log::Any. Most of its API and implementation have been taken from Log::Any::Dispatch.</p>
<p>Using &quot;Log::Any::Test&quot; signals &quot;Log::Any&quot; to send all subsequent log messages to a single global in-memory buffer and to make the log proxy provide a number of testing functions. To use it, load &quot;Log::Any::Test&quot; before anything that loads &quot;Log::Any&quot;. To actually use the test methods, you need to load &quot;Log::Any&quot; and get a log object from it, as shown in the &quot;SYNOPSIS&quot;.</p> <h2>METHODS</h2>
<p>The test_name is optional in the *_ok methods; a reasonable default will be provided.</p>
<dl> 
<dt>msgs ()</dt> 
<dd>Returns the current contents of the global log buffer as an array reference, where each element is a hash containing a <i>category</i>, <i>level</i>, and <i>message</i> key. e.g.  <pre>  {
    category =&gt; 'Foo',
    level =&gt; 'error',
    message =&gt; 'this is an error'
  },
  {
    category =&gt; 'Bar::Baz',
    level =&gt; 'debug',
    message =&gt; 'this is a debug'
  }
    </pre> </dd> 
<dt>contains_ok ($regex[, $test_name])</dt> 
<dd>Tests that a message in the log buffer matches <i>$regex</i><i></i>. On success, the message is <i>removed</i> from the log buffer (but any other matches are left untouched).</dd> 
<dt>does_not_contain_ok ($regex[, $test_name])</dt> 
<dd>Tests that no message in the log buffer matches <i>$regex</i><i></i>.</dd> 
<dt>category_contains_ok ($category, $regex[, $test_name])</dt> 
<dd>Tests that a message in the log buffer from a specific category matches <i>$regex</i><i></i>. On success, the message is <i>removed</i> from the log buffer (but any other matches are left untouched).</dd> 
<dt>category_does_not_contain_ok ($category, $regex[, $test_name])</dt> 
<dd>Tests that no message from a specific category in the log buffer matches <i>$regex</i><i></i>.</dd> 
<dt>empty_ok ([$test_name])</dt> 
<dd>Tests that there is no log buffer left. On failure, the log buffer is cleared to limit further cascading failures.</dd> 
<dt>contains_only_ok ($regex[, $test_name])</dt> 
<dd>Tests that there is a single message in the log buffer and it matches <i>$regex</i><i></i>. On success, the message is removed.</dd> 
<dt>clear ()</dt> 
<dd>Clears the log buffer.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Log::Any, Test::Log::Dispatch</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Doug Bell &lt;preaction@cpan.org&gt;</li> <li>Daniel Pittman &lt;daniel@rimspace.net&gt;</li> <li>Stephen Thirlwall &lt;sdt@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Jonathan Swartz, David Golden, and Doug Bell.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

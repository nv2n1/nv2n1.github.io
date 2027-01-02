---
title: "Test::Log::Log4perl(3)"
name: "test-log-log4perl"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-log-log4perl/"
description: "Test::Log::Log4perl – test log4perl"
---

<p>Test::Log::Log4perl – test log4perl</p> <h2>SYNOPSIS</h2>
<pre><code>  # setup l4p
  use Log::Log4Perl;
  # do your normal Log::Log4Perl setup here
  use Test::Log::Log4perl;
  # get the loggers
  my $logger  = Log::Log4perl-&gt;get_logger("Foo::Bar");
  my $tlogger = Test::Log::Log4perl-&gt;get_logger("Foo::Bar");
  # test l4p
  Test::Log::Log4perl-&gt;start();
  # declare we're going to log something
  $tlogger-&gt;error("This is a test");
  # log that something
  $logger-&gt;error("This is a test");
  # test that those things matched
  Test::Log::Log4perl-&gt;end("Test that that logs okay");
  # we also have a simplified version:
  {
    my $foo = Test::Log::Log4perl-&gt;expect(['foo.bar.quux', warn =&gt; qr/hello/ ]);
    # ... do something that should log 'hello'
  }
  # $foo goes out of scope; this triggers the test.</code></pre><h2>DESCRIPTION</h2>
<p>This module can be used to test that you're logging the right thing with Log::Log4perl. It checks that we get what, and only what, we expect logged by your code.</p>
<p>The basic process is very simple. Within your test script you get one or more loggers from <b>Test::Log::Log4perl</b> with the &quot;get_logger&quot; method just like you would with <b>Log::Log4perl</b>. You're going to use these loggers to declare what you think the code you're going to test should be logging.</p>

<pre>  # declare a bunch of test loggers
  my $tlogger = Test::Log::Log4perl-&gt;get_logger(&quot;Foo::Bar&quot;);
</pre>
<p>Then, for each test you want to do you need to start up the module.</p>

<pre>  # start the test
  Test::Log::Log4perl-&gt;start();
</pre>
<p>This diverts all subsequent attempts <b>Log::Log4perl</b> makes to log stuff and records them internally rather than passing them though to the Log4perl appenders as normal.</p>
<p>You then need to declare with the loggers we created earlier what we hope Log4perl will be asked to log. This is the same syntax as Test::Log::Log4perl uses, except if you want you can use regular expressions:</p>

<pre>  $tlogger-&gt;debug(&quot;fish&quot;);
  $tlogger-&gt;warn(qr/bar/);
</pre>
<p>You then need to run your code that you're testing.</p>

<pre>  # call some code that hopefully will call the log4perl methods
  # 'debug' with &quot;fish&quot; and 'warn' with something that contains 'bar'
  some_code();
</pre>
<p>We finally need to tell <b>Test::Log4Perl</b> that we're done and it should do the comparisons.</p>

<pre>  # start the test
  Test::Log::Log4perl-&gt;end(&quot;test name&quot;);
</pre> <h3>Methods</h3>
<dl> 
<dt>get_logger($category)</dt> 
<dd>Returns a new instance of Test::Log::Log4perl that can be used to log expected messages in the category passed.</dd> 
<dt>Test::Log::Log4perl-&gt;expect(%start_args, ['dotted.path', 'warn' =&gt; qr(this), 'warn' =&gt; qr(that)], ..)</dt> 
<dd>Class convenience method. Used like this:  <pre>  { # start local scope
    my $foo = Test::Log::Log4perl-&gt;expect(['foo.bar.quux', warn =&gt; qr/hello/ ]);
    # ... do something that should log 'hello'
  } # $foo goes out of scope; this triggers the test.
    </pre> </dd> 
<dt>start</dt> 
<dd>Class method. Start logging. When you call this method it temporarily redirects all logging from the standard logging locations to the internal logging routine until end is called. Takes parameters to change the behavior of this (and only this) test. See below.</dd> 
<dt>debug(@what)</dt> 
 
<dt>info(@what)</dt> 
 
<dt>warn(@what)</dt> 
 
<dt>error(@what)</dt> 
 
<dt>fatal(@what)</dt> 
<dd>Instance methods. String of things that you're expecting to log, at the level you're expecting them, in what class.</dd> 
<dt><b>end()</b></dt> 
 
<dt>end($name)</dt> 
<dd>Ends the test and compares what we've got with what we expected. Switches logging back from being captured to going to wherever it was originally directed in the config.</dd>
</dl> <h3>Ignoring All Logging Messages</h3>
<p>Sometimes you're going to be testing something that generates a load of spurious log messages that you simply want to ignore without testing their contents, but you don't want to have to reconfigure your log file. The simplest way to do this is to do:</p>

<pre>  use Test::Log::Log4perl;
  Test::Log::Log4perl-&gt;suppress_logging;
</pre>
<p>All logging functions stop working. Do not alter the Logging classes (for example, by changing the config file and use Log4perl's &quot;init_and_watch&quot; functionality) after this call has been made.</p>
<p>This function will be effectively a no-op if the environmental variable &quot;NO_SUPPRESS_LOGGING&quot; is set to a true value (so if your code is behaving weirdly you can turn all the logging back on from the command line without changing any of the code)</p> <h3>Selectively Ignoring Logging Messages By Priority</h3>
<p>It's a bad idea to completely ignore all messages. What you probably want to do is ignore some of the trivial messages that you don't care about, and just test that there aren't any unexpected messages of a set priority.</p>
<p>You can temporarily ignore any logging messages that are made by passing parameters to the &quot;start&quot; routine</p>

<pre>  # for this test, just ignore DEBUG, INFO, and WARN
  Test::Log::Log4perl-&gt;start( ignore_priority =&gt; &quot;warn&quot; );
  # you can use the levels constants to do the same thing
  use Log::Log4perl qw(:levels);
  Test::Log::Log4perl-&gt;start( ignore_priority =&gt; $WARN );
</pre>
<p>You might want to ignore all logging events at all (this can be used as quick way to not test the actual log messages, but just ignore the output.</p>

<pre>  # for this test, ignore everything
  Test::Log::Log4perl-&gt;start( ignore_priority =&gt; &quot;everything&quot; );
  # contary to readability, the same thing (try not to write this)
  use Log::Log4perl qw(:levels);
  Test::Log::Log4perl-&gt;start( ignore_priority =&gt; $OFF );
</pre>
<p>Or you might want to not ignore anything (which is the default, unless you've played with the method calls mentioned below:)</p>

<pre>  # for this test, ignore nothing
  Test::Log::Log4perl-&gt;start( ignore_priority =&gt; &quot;nothing&quot; );
  # contary to readability, the same thing (try not to write this)
  use Log::Log4perl qw(:levels);
  Test::Log::Log4perl-&gt;start( ignore_priority =&gt; $ALL );
</pre>
<p>You can also permanently effect what things are ignored with the &quot;ignore_priority&quot; method call. This persists between tests and isn't automatically reset after each call to &quot;start&quot;.</p>

<pre>  # ignore DEBUG, INFO and WARN for all future tests
  Test::Log::Log4perl-&gt;ignore_priority(&quot;warn&quot;);
  # you can use the levels constants to do the same thing
  use Log::Log4perl qw(:levels);
  Test::Log::Log4perl-&gt;ignore_priority($WARN);
  # ignore everything (no log messages will be logged)
  Test::Log::Log4perl-&gt;ignore_priority(&quot;everything&quot;);
  # ignore nothing (messages will be logged reguardless of priority)
  Test::Log::Log4perl-&gt;ignore_priority(&quot;nothing&quot;);
</pre>
<p>Obviously, you may temporarily override whatever permanent.</p> <h2>BUGS</h2>
<p>Logging methods don't return the number of appenders they've written to (or rather, they do, as it's always zero.)</p>
<p>Changing the config file (if you're watching it) while this is testing / suppressing everything will probably break everything. As will creating new appenders, etc...</p> <h2>AUTHOR</h2>
<pre>  Chia-liang Kao &lt;clkao@clkao.org&gt;
  Mark Fowler &lt;mark@twoshortplanks.com&gt;
</pre> <h2>COPYRIGHT</h2>
<pre>  Copyright 2010 Chia-liang Kao all rights reserved.
  Copyright 2005 Fotango Ltd all rights reserved.
  Licensed under the same terms as Perl itself.
</pre>

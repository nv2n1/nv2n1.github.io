---
title: "Log::Any::Proxy::WithStackTrace(3)"
name: "log-any-proxy-withstacktrace"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-any-proxy-withstacktrace/"
description: "Log::Any::Proxy::WithStackTrace – Log::Any proxy to upgrade string errors to objects with stack traces"
---

<p>Log::Any::Proxy::WithStackTrace – Log::Any proxy to upgrade string errors to objects with stack traces</p> <h2>VERSION</h2>
<p>version 1.720</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Any qw( $log, proxy_class =&gt; 'WithStackTrace' );
  # Allow stack trace call stack arguments to be logged:
  use Log::Any qw( $log, proxy_class =&gt; 'WithStackTrace',
                         proxy_show_stack_trace_args =&gt; 1 );
  # Configure some adapter that knows how to:
  #  1) handle structured data, and
  #  2) handle message objects which have a "stack_trace" method:
  Log::Any::Adapter-&gt;set($adapter);
  $log-&gt;error("Help!");   # stack trace gets automatically added,
                          # starting from this line of code</code></pre><h2>DESCRIPTION</h2>
<p>Some log adapters, like Log::Any::Adapter::Sentry::Raven, are able to take advantage of being passed message objects that contain a stack trace. However if a stack trace is not available, and fallback logic is used to generate one, the resulting trace can be confusing if it begins relative to where the log adapter was called, and not relative to where the logging method was originally called.</p>
<p>With this proxy in place, if any logging method is called with a log message that is a non-reference scalar (i.e. a string), that log message will be upgraded into a &quot;Log::Any::MessageWithStackTrace&quot; object with a &quot;stack_trace&quot; method, and that method will return a trace relative to where the logging method was called. A string overload is provided on the object to return the original log message.</p>
<p>Additionally, any call stack arguments in the stack trace will be deleted before logging, to avoid accidentally logging sensitive data. This happens both for message objects that were auto-generated from string messages, as well as for message objects that were passed in directly (if they appear to have a stack trace method). This default argument scrubbing behavior can be turned off by specifying a true value for the &quot;proxy_show_stack_trace_args&quot; import flag.</p>
<p><b>Important:</b> This proxy should be used with a Log::Any::Adapter that is configured to handle structured data. Otherwise the object created here will just get stringified before it can be used to access the stack trace.</p> <h2>METHODS</h2> <h3>maybe_upgrade_with_stack_trace</h3>
<pre>  @args = $self-&gt;maybe_upgrade_with_stack_trace(@args);
</pre>
<p>This is an internal-use method that will convert a non-reference scalar message into a &quot;Log::Any::MessageWithStackTrace&quot; object with a &quot;stack_trace&quot; method. A string overload is provided to return the original message.</p>
<p>Stack trace args are scrubbed out in case they contain sensitive data, unless the &quot;proxy_show_stack_trace_args&quot; option has been set.</p> <h3>maybe_delete_stack_trace_args</h3>
<pre>  $self-&gt;maybe_delete_stack_trace_args($arg);
</pre>
<p>This is an internal-use method that, given a single argument that is a reference, tries to figure out whether the argument is an object with a stack trace, and if so tries to delete any stack trace args.</p>
<p>The logic is based on Devel::StackTrace::Extract.</p>
<p>It specifically looks for objects with a &quot;stack_trace&quot; method (which should catch anything that does StackTrace::Auto, including anything that does Throwable::Error), or a &quot;trace&quot; method (used by Exception::Class and Moose::Exception and friends).</p>
<p>It specifically ignores Mojo::Exception objects, because their stack traces don't contain any call stack args.</p> <h3>delete_args_from_stack_trace($trace)</h3>
<pre>  $self-&gt;delete_args_from_stack_trace($trace)
</pre>
<p>To scrub potentially sensitive data from &quot;Devel::StackTrace&quot; arguments, this method deletes arguments from all of the &quot;Devel::StackTrace::Frame&quot; in the trace.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Doug Bell &lt;preaction@cpan.org&gt;</li> <li>Daniel Pittman &lt;daniel@rimspace.net&gt;</li> <li>Stephen Thirlwall &lt;sdt@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Jonathan Swartz, David Golden, and Doug Bell.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "Log::Dispatch::Array(3)"
name: "log-dispatch-array"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-array/"
description: "Log::Dispatch::Array – log events to an array (reference)"
---

<p>Log::Dispatch::Array – log events to an array (reference)</p> <h2>VERSION</h2>
<p>version 1.005</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Dispatch;
  use Log::Dispatch::Array;
  my $log = Log::Dispatch-&gt;new;
  my $target = [];
  $log-&gt;add(Log::Dispatch::Array-&gt;new(
    name      =&gt; 'text_table',
    min_level =&gt; 'debug',
    array     =&gt; $target,
  ));
  $log-&gt;warn($_) for @events;
  # now $target refers to an array of events</code></pre><h2>DESCRIPTION</h2>
<p>This provides a Log::Dispatch log output system that appends logged events to an array reference. This is probably only useful for testing the logging of your code.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>new</h3>
<pre> my $table_log = Log::Dispatch::Array-&gt;new(\%arg);
</pre>
<p>This method constructs a new Log::Dispatch::Array output object. Valid arguments are:</p>

<pre>  array - a reference to an array to append to; defaults to an attr on
          $table_log
</pre> <h3>array</h3>
<p>This method returns a reference to the array to which logging is being performed.</p> <h3>log_message</h3>
<p>This is the method which performs the actual logging, as detailed by Log::Dispatch::Output.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

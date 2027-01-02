---
title: "Log::Contextual::SimpleLogger(3)"
name: "log-contextual-simplelogger"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-contextual-simplelogger/"
description: "Log::Contextual::SimpleLogger – Super simple logger made for playing with Log::Contextual"
---

<p>Log::Contextual::SimpleLogger – Super simple logger made for playing with Log::Contextual</p> <h2>VERSION</h2>
<p>version 0.009001</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Contextual::SimpleLogger;
  use Log::Contextual qw( :log ),
    -logger =&gt; Log::Contextual::SimpleLogger-&gt;new({ levels =&gt; [qw( debug )]});
  log_info { 'program started' }; # no-op because info is not in levels
  sub foo {
    log_debug { 'entered foo' };
    ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module is a simple logger made mostly for demonstration and initial experimentation with Log::Contextual. We recommend you use a real logger instead. For something more serious but not overly complicated, take a look at Log::Dispatchouli.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Arguments: &quot;Dict[ <br/> levels =&gt; Optional[ArrayRef[Str]], <br/> levels_upto =&gt; Level, <br/> coderef =&gt; Optional[CodeRef], ] $conf&quot;</p>

<pre>  my $l = Log::Contextual::SimpleLogger-&gt;new({
    levels  =&gt; [qw( info warn )],
    coderef =&gt; sub { print @_ }, # the default prints to STDERR
  });
</pre>
<p>or</p>

<pre>  my $l = Log::Contextual::SimpleLogger-&gt;new({
    levels_upto =&gt; 'debug',
    coderef     =&gt; sub { print @_ }, # the default prints to STDERR
  });
</pre>
<p>Creates a new SimpleLogger object with the passed levels enabled and optionally a &quot;CodeRef&quot; may be passed to modify how the logs are output/stored.</p>
<p>&quot;levels_upto&quot; enables all the levels up to and including the level passed.</p>
<p>Levels may contain:</p>

<pre>  trace
  debug
  info
  warn
  error
  fatal
</pre> <h3>$level</h3>
<p>Arguments: @anything</p>
<p>All of the following six methods work the same. The basic pattern is:</p>

<pre>  sub $level {
    my $self = shift;
    print STDERR &quot;[$level] &quot; . join qq{\n}, @_;
      if $self-&gt;is_$level;
  }
</pre>
<p><i>trace</i></p>

<pre>  $l-&gt;trace( 'entered method foo with args ' join q{,}, @args );
</pre>
<p><i>debug</i></p>

<pre>  $l-&gt;debug( 'entered method foo' );
</pre>
<p><i>info</i></p>

<pre>  $l-&gt;info( 'started process foo' );
</pre>
<p><i>warn</i></p>

<pre>  $l-&gt;warn( 'possible misconfiguration at line 10' );
</pre>
<p><i>error</i></p>

<pre>  $l-&gt;error( 'non-numeric user input!' );
</pre>
<p><i>fatal</i></p>

<pre>  $l-&gt;fatal( '1 is never equal to 0!' );
</pre>
<p><b>Note:</b> &quot;fatal&quot; does not call &quot;die&quot; for you, see &quot;EXCEPTIONS AND ERROR HANDLING&quot; in Log::Contextual</p> <h3>is_$level</h3>
<p>All of the following six functions just return true if their respective level is enabled.</p>
<p><i>is_trace</i></p>

<pre>  say 'tracing' if $l-&gt;is_trace;
</pre>
<p><i>is_debug</i></p>

<pre>  say 'debuging' if $l-&gt;is_debug;
</pre>
<p><i>is_info</i></p>

<pre>  say q{info'ing} if $l-&gt;is_info;
</pre>
<p><i>is_warn</i></p>

<pre>  say 'warning' if $l-&gt;is_warn;
</pre>
<p><i>is_error</i></p>

<pre>  say 'erroring' if $l-&gt;is_error;
</pre>
<p><i>is_fatal</i></p>

<pre>  say q{fatal'ing} if $l-&gt;is_fatal;
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/haarg/Log-Contextual/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

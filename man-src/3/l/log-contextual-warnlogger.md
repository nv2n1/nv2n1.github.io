---
title: "Log::Contextual::WarnLogger(3)"
name: "log-contextual-warnlogger"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-contextual-warnlogger/"
description: "Log::Contextual::WarnLogger – logger for libraries using Log::Contextual"
---

<p>Log::Contextual::WarnLogger – logger for libraries using Log::Contextual</p> <h2>VERSION</h2>
<p>version 0.009001</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Package;
  use Log::Contextual::WarnLogger;
  use Log::Contextual qw( :log ),
    -default_logger =&gt; Log::Contextual::WarnLogger-&gt;new({
      env_prefix =&gt; 'MY_PACKAGE',
      levels =&gt; [ qw(debug info notice warning error critical alert emergency) ],
    });
  # warns '[info] program started' if $ENV{MY_PACKAGE_TRACE} is set
  log_info { 'program started' }; # no-op because info is not in levels
  sub foo {
    # warns '[debug] entered foo' if $ENV{MY_PACKAGE_DEBUG} is set
    log_debug { 'entered foo' };
    ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module is a simple logger made for libraries using Log::Contextual. We recommend the use of this logger as your default logger as it is simple and useful for most users, yet users can use &quot;set_logger&quot; in Log::Contextual to override your choice of logger in their own code thanks to the way Log::Contextual works.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Arguments: &quot;Dict[ env_prefix =&gt; Str, levels =&gt; List ] $conf&quot;</p>

<pre>  my $l = Log::Contextual::WarnLogger-&gt;new({ env_prefix =&gt; 'BAR' });
</pre>
<p>or:</p>

<pre>  my $l = Log::Contextual::WarnLogger-&gt;new({
    env_prefix =&gt; 'BAR',
    levels =&gt; [ 'level1', 'level2' ],
  });
</pre>
<p>Creates a new logger object where &quot;env_prefix&quot; defines what the prefix is for the environment variables that will be checked for the log levels.</p>
<p>The log levels may be customized, but if not defined, these are used:</p>
<dl> 
<dt>trace</dt> 
 
<dt>debug</dt> 
 
<dt>info</dt> 
 
<dt>warn</dt> 
 
<dt>error</dt> 
 
<dt>fatal</dt> 

</dl>
<p>For example, if &quot;env_prefix&quot; is set to &quot;FREWS_PACKAGE&quot; the following environment variables will be used:</p>

<pre>  FREWS_PACKAGE_UPTO
  FREWS_PACKAGE_TRACE
  FREWS_PACKAGE_DEBUG
  FREWS_PACKAGE_INFO
  FREWS_PACKAGE_WARN
  FREWS_PACKAGE_ERROR
  FREWS_PACKAGE_FATAL
</pre>
<p>Note that &quot;UPTO&quot; is a convenience variable. If you set &quot;FOO_UPTO=TRACE&quot; it will enable all log levels. Similarly, if you set it to &quot;FATAL&quot; only fatal will be enabled.</p> <h3>$level</h3>
<p>Arguments: @anything</p>
<p>All of the following six methods work the same. The basic pattern is:</p>

<pre>  sub $level {
    my $self = shift;
    warn &quot;[$level] &quot; . join qq{\n}, @_;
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
<p>If different levels are specified, appropriate functions named for your custom levels work as you expect.</p>
<p><b>Note:</b> &quot;fatal&quot; does not call &quot;die&quot; for you, see &quot;EXCEPTIONS AND ERROR HANDLING&quot; in Log::Contextual</p> <h3>is_$level</h3>
<p>All of the following six functions just return true if their respective environment variable is enabled.</p>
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
</pre>
<p>If different levels are specified, appropriate is_$level functions work as you would expect.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/haarg/Log-Contextual/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

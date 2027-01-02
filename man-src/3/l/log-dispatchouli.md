---
title: "Log::Dispatchouli(3)"
name: "log-dispatchouli"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatchouli/"
description: "Log::Dispatchouli – a simple wrapper around Log::Dispatch"
---

<p>Log::Dispatchouli – a simple wrapper around Log::Dispatch</p> <h2>VERSION</h2>
<p>version 3.101</p> <h2>SYNOPSIS</h2>
<pre><code>  my $logger = Log::Dispatchouli-&gt;new({
    ident     =&gt; 'stuff-purger',
    facility  =&gt; 'daemon',
    to_stdout =&gt; $opt-&gt;{print},
    debug     =&gt; $opt-&gt;{verbose}
  });
  $logger-&gt;log([ "There are %s items left to purge...", $stuff_left ]);
  $logger-&gt;log_debug("this is extra often-ignored debugging log");
  $logger-&gt;log_fatal("Now we will die!!");</code></pre><h2>DESCRIPTION</h2>
<p>Log::Dispatchouli is a thin layer above Log::Dispatch and meant to make it dead simple to add logging to a program without having to think much about categories, facilities, levels, or things like that. It is meant to make logging just configurable enough that you can find the logs you want and just easy enough that you will actually log things.</p>
<p>Log::Dispatchouli can log to syslog (if you specify a facility), standard error or standard output, to a file, or to an array in memory. That last one is mostly useful for testing.</p>
<p>In addition to providing as simple a way to get a handle for logging operations, Log::Dispatchouli uses String::Flogger to process the things to be logged, meaning you can easily log data structures. Basically: strings are logged as is, arrayrefs are taken as (sprintf format, args), and subroutines are called only if needed. For more information read the String::Flogger docs.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $logger = Log::Dispatchouli-&gt;new(\%arg);
</pre>
<p>This returns a new logger, a Log::Dispatchouli object.</p>
<p>Valid arguments are:</p>

<pre>  ident       - the name of the thing logging (mandatory)
  to_self     - log to the logger object for testing; default: false
  to_stdout   - log to STDOUT; default: false
  to_stderr   - log to STDERR; default: false
  facility    - to which syslog facility to send logs; default: none
  to_file     - DEPRECATED: this option will be removed in 2025
                log to PROGRAM_NAME.YYYYMMDD in the log path; default: false
  log_file    - a leaf name for the file to log to with to_file
  log_path    - path in which to log to file; defaults to DISPATCHOULI_PATH
                environment variable or, failing that, to your system's tmpdir
  file_format - this optional coderef is passed the message to be logged
                and returns the text to write out
  log_pid     - if 1, prefix all log entries with the pid; default: true
                can also be a comma-delimited list of log targets where pid is
                logged, like &quot;stderr,syslog&quot;; mostly useful for logging pid in
                syslog, but not on standard I/O
  fail_fatal  - a boolean; if true, failure to log is fatal; default: true
  muted       - a boolean; if true, only fatals are logged; default: false
  debug       - a boolean; if true, log_debug method is not a no-op
                defaults to the truth of the DISPATCHOULI_DEBUG env var
  quiet_fatal - 'stderr' or 'stdout' or an arrayref of zero, one, or both
                fatal log messages will not be logged to these
                (default: stderr)
  config_id   - a name for this logger's config; rarely needed!
  syslog_socket - a value for Sys::Syslog's &quot;socket&quot; arg; default: &quot;native&quot;
</pre>
<p>The log path is either <i>/tmp</i> or the value of the <i>DISPATCHOULI_PATH</i> env var.</p>
<p>If the <i>DISPATCHOULI_NOSYSLOG</i> env var is true, we don't log to syslog.</p> <h3>enable_stdout</h3> <h3>enable_stderr</h3>
<p>These methods turn on logging to STDOUT or STDERR, respectively. If that logging has already been enabled, these methods do nothing.</p>
<p>There is not, yet, a <i>disable</i> version of these methods.</p> <h3>log</h3>
<pre>  $logger-&gt;log(@messages);
  $logger-&gt;log(\%arg, @messages);
</pre>
<p>This method uses String::Flogger on the input, then <i>unconditionally</i> logs the result. Each message is flogged individually, then joined with spaces.</p>
<p>If the first argument is a hashref, it will be used as extra arguments to logging. It may include a &quot;prefix&quot; entry to preprocess the message by prepending a string (if the prefix is a string) or calling a subroutine to generate a new message (if the prefix is a coderef).</p> <h3>log_fatal</h3>
<p>This behaves like the &quot;log&quot; method, but will throw the logged string as an exception after logging.</p>
<p>This method can also be called as &quot;fatal&quot;, to match other popular logging interfaces. <b>If you want to override this method, you must override</b> <b></b><b>&quot;log_fatal&quot;</b><b> and not </b><b>&quot;fatal&quot;</b>.</p> <h3>log_debug</h3>
<p>This behaves like the &quot;log&quot; method, but will only log (at the debug level) if the logger object has its debug property set to true.</p>
<p>This method can also be called as &quot;debug&quot;, to match other popular logging interfaces. <b>If you want to override this method, you must override</b> <b></b><b>&quot;log_debug&quot;</b><b> and not </b><b>&quot;debug&quot;</b>.</p> <h3>log_event</h3>
<p>This method is like &quot;log&quot;, but is used for structured logging instead of free form text. It's invoked like this:</p>

<pre>  $logger-&gt;log($event_type =&gt; $data_ref);
</pre>
<p>$event_type should be a simple string, probably a valid identifier, that identifies the kind of event being logged. It is suggested, but not required, that all events of the same type have the same kind of structured data in them.</p>
<p>$data_ref is a set of key/value pairs of data to log in this event. It can be an arrayref (in which case the ordering of pairs is preserved) or a hashref (in which case they are sorted by key).</p>
<p>The logged string will be in logfmt format, meaning a series of key=value pairs separated by spaces and following these rules:</p>
<ul> <li>an &quot;identifier&quot; is a string of printable ASCII characters between &quot;!&quot; and &quot;~&quot;, excluding &quot;\&quot; and &quot;=&quot;</li> <li>keys must be valid identifiers</li> <li>if a key is empty, &quot;~&quot; is used instead</li> <li>if a key contains characters not permitted in an identifier, they are replaced by &quot;?&quot;</li> <li>values must <i>either</i> be valid identifiers, or be quoted</li> <li>quoted value start and end with &quot;&quot;&quot;</li> <li>in a quoted value, &quot;&quot;&quot; becomes &quot;\&quot;&quot;, &quot;\&quot; becomes &quot;\\&quot;, newline and carriage return become &quot;\n&quot; and &quot;\r&quot; respectively, and other control characters are replaced with &quot;\u{....}&quot; where the contents of the braces are the hex value of the control character</li>
</ul>
<p>When values are undef, they are represented as &quot;~&quot;.</p>
<p>When values are array references, the index/values are mapped over, so that:</p>

<pre>  key =&gt; [ 'a', 'b' ]
</pre>
<p>becomes</p>

<pre>  key.0=a key.1=b
</pre>
<p>When values are hash references, the key/values are mapped, with keys sorted, so that:</p>

<pre>  key =&gt; { b =&gt; 2, a =&gt; 1 }
</pre>
<p>becomes</p>

<pre>  key.a=1 key.b=2
</pre>
<p>This expansion is performed recursively. If a value itself recurses, appearances of a reference after the first time will be replaced with a string like &quot;&amp;foo.bar&quot;, pointing to the first occurrence. <i>This is not meant to be</i> <i>a robust serialization mechanism.</i> It's just here to help you be a little lazy. Don't push the limits.</p>
<p>If the value in $data_ref is a code reference, it will be called and its result logged. If its result is also a code reference, you get whatever garbage that code reference stringifies to.</p>
<p>If the value in $data_ref is a reference reference, then the referenced scalar will be passed to String::Flogger, and the resulting string will be used as the value to log. That string will be quoted as described above, if needed.</p> <h3>log_debug_event</h3>
<p>This method is just like &quot;log_event&quot;, but will log nothing unless the logger has its &quot;debug&quot; property set to true.</p> <h3>set_debug</h3>
<pre>  $logger-&gt;set_debug($bool);
</pre>
<p>This sets the logger's debug property, which affects the behavior of &quot;log_debug&quot;.</p> <h3>get_debug</h3>
<p>This gets the logger's debug property, which affects the behavior of &quot;log_debug&quot;.</p> <h3>clear_debug</h3>
<p>This method does nothing, and is only useful for Log::Dispatchouli::Proxy objects. See Methods for Proxy Loggers, below.</p> <h3>set_muted</h3>
<pre>  $logger-&gt;set_muted($bool);
</pre>
<p>This sets the logger's muted property, which affects the behavior of &quot;log&quot;.</p> <h3>get_muted</h3>
<p>This gets the logger's muted property, which affects the behavior of &quot;log&quot;.</p> <h3>clear_muted</h3>
<p>This method does nothing, and is only useful for Log::Dispatchouli::Proxy objects. See Methods for Proxy Loggers, below.</p> <h3>get_prefix</h3>
<pre>  my $prefix = $logger-&gt;get_prefix;
</pre>
<p>This method returns the currently-set prefix for the logger, which may be a string or code reference or undef. See Logger Prefix.</p> <h3>set_prefix</h3>
<pre>  $logger-&gt;set_prefix( $new_prefix );
</pre>
<p>This method changes the prefix. See Logger Prefix.</p> <h3>clear_prefix</h3>
<p>This method clears any set logger prefix. (It can also be called as &quot;unset_prefix&quot;, but this is deprecated. See Logger Prefix.</p> <h3>ident</h3>
<p>This method returns the logger's ident.</p> <h3>config_id</h3>
<p>This method returns the logger's configuration id, which defaults to its ident. This can be used to make two loggers equivalent in Log::Dispatchouli::Global so that trying to reinitialize with a new logger with the same &quot;config_id&quot; as the current logger will not throw an exception, and will simply do no thing.</p> <h3>flog_messages</h3>
<pre>  my $str = $logger-&gt;flog_messages($m1, $m2, ...);
</pre>
<p>This returns the string that would have been logged if the given arguments had been passed to &quot;$logger-&gt;log(...)&quot;, without regard for log level, debugging, or the like.</p>
<p>Unlike using the logger's string flogger, this will include any relevant prefix strings.</p> <h3>fmt_event</h3>
<pre>  my $str = $logger-&gt;fmt_event($event_type =&gt; $data_ref);
</pre>
<p>This method is equivalent to &quot;flog_messages&quot;, but for an event. It returns the string format of the event, including all relevant prefixes.</p> <h3>dispatcher</h3>
<p>This returns the underlying Log::Dispatch object. This is not the method you're looking for. Move along.</p> <h3>stdio_dispatcher_class</h3>
<p>This method is an experimental feature to allow you to pick an alternate dispatch class for stderr and stdio. By default, Log::Dispatch::Screen is used. <b>This feature may go away at any time.</b></p> <h2>LOGGER PREFIX</h2>
<p>Log messages may be prepended with information to set context. This can be set at a logger level or per log item. The simplest example is:</p>

<pre>  my $logger = Log::Dispatchouli-&gt;new( ... );
  $logger-&gt;set_prefix(&quot;Batch 123: &quot;);
  $logger-&gt;log(&quot;begun processing&quot;);
  # ...
  $logger-&gt;log(&quot;finished processing&quot;);
</pre>
<p>The above will log something like:</p>

<pre>  Batch 123: begun processing
  Batch 123: finished processing
</pre>
<p>To pass a prefix per-message:</p>

<pre>  $logger-&gt;log({ prefix =&gt; 'Sub-Item 234: ' }, 'error!')
  # Logs: Batch 123: Sub-Item 234: error!
</pre>
<p>If the prefix is a string, it is prepended to each line of the message. If it is a coderef, it is called and passed the message to be logged. The return value is logged instead.</p>
<p>Proxy loggers also have their own prefix settings, which accumulate. So:</p>

<pre>  my $proxy = $logger-&gt;proxy({ proxy_prefix =&gt; 'Subsystem 12: ' });
  $proxy-&gt;set_prefix('Page 9: ');
  $proxy-&gt;log({ prefix =&gt; 'Paragraph 6: ' }, 'Done.');
</pre>
<p>...will log...</p>

<pre>  Batch 123: Subsystem 12: Page 9: Paragraph 6: Done.
</pre> <h2>METHODS FOR SUBCLASSING</h2> <h3>string_flogger</h3>
<p>This method returns the thing on which <i>flog</i> will be called to format log messages. By default, it just returns &quot;String::Flogger&quot;</p> <h3>env_prefix</h3>
<p>This method should return a string used as a prefix to find environment variables that affect the logger's behavior. For example, if this method returns &quot;XYZZY&quot; then when checking the environment for a default value for the &quot;debug&quot; parameter, Log::Dispatchouli will first check &quot;XYZZY_DEBUG&quot;, then &quot;DISPATCHOULI_DEBUG&quot;.</p>
<p>By default, this method returns &quot;()&quot;, which means no extra environment variable is checked.</p> <h3>env_value</h3>
<pre>  my $value = $logger-&gt;env_value('DEBUG');
</pre>
<p>This method returns the value for the environment variable suffix given. For example, the example given, calling with &quot;DEBUG&quot; will check &quot;DISPATCHOULI_DEBUG&quot;.</p> <h2>METHODS FOR TESTING</h2> <h3>new_tester</h3>
<pre>  my $logger = Log::Dispatchouli-&gt;new_tester( \%arg );
</pre>
<p>This returns a new logger that logs only &quot;to_self&quot;. It's useful in testing. If no &quot;ident&quot; arg is provided, one will be generated. &quot;log_pid&quot; is off by default, but can be overridden.</p>
<p>&quot;\%arg&quot; is optional.</p> <h3>events</h3>
<p>This method returns the arrayref of events logged to an array in memory (in the logger). If the logger is not logging &quot;to_self&quot; this raises an exception.</p> <h3>clear_events</h3>
<p>This method empties the current sequence of events logged into an array in memory. If the logger is not logging &quot;to_self&quot; this raises an exception.</p> <h2>METHODS FOR PROXY LOGGERS</h2> <h3>proxy</h3>
<pre>  my $proxy_logger = $logger-&gt;proxy( \%arg );
</pre>
<p>This method returns a new proxy logger -- an instance of Log::Dispatchouli::Proxy -- which will log through the given logger, but which may have some settings localized.</p>
<p>%arg is optional. It may contain the following entries:</p>
<dl> 
<dt>proxy_prefix</dt> 
<dd>This is a prefix that will be applied to anything the proxy logger logs, and cannot be changed.</dd> 
<dt>proxy_ctx</dt> 
<dd>This is data to be inserted in front of event data logged through the proxy. It will appear <i>after</i> the &quot;event&quot; key but before the logged event data. It can be in the same format as the $data_ref argument to &quot;log_event&quot;.</dd> 
<dt>debug</dt> 
<dd>This can be set to true or false to change the proxy's &quot;am I in debug mode?&quot; setting. It can be changed or cleared later on the proxy.</dd>
</dl> <h3>parent</h3> <h3>logger</h3>
<p>These methods return the logger itself. (They're more useful when called on proxy loggers.)</p> <h2>METHODS FOR API COMPATIBILITY</h2>
<p>To provide compatibility with some other loggers, most specifically Log::Contextual, the following methods are provided. You should not use these methods without a good reason, and you should never subclass them. Instead, subclass the methods they call.</p>
<dl> 
<dt>is_debug</dt> 
<dd>This method calls &quot;get_debug&quot;.</dd> 
<dt>is_info</dt> 
 
<dt>is_fatal</dt> 
<dd>These methods return true.</dd> 
<dt>info</dt> 
 
<dt>fatal</dt> 
 
<dt>debug</dt> 
<dd>These methods redispatch to &quot;log&quot;, &quot;log_fatal&quot;, and &quot;log_debug&quot; respectively.</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Log::Dispatch</li> <li>String::Flogger</li>
</ul> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Charlie Garrison &lt;cng@garrison.com.au&gt;</li> <li>Christopher J. Madsen &lt;perl@cjmweb.net&gt;</li> <li>Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</li> <li>Dan Book &lt;grinnz@gmail.com&gt;</li> <li>George Hartzell &lt;hartzell@alerce.com&gt;</li> <li>Jon Stuart &lt;jon@fastmailteam.com&gt;</li> <li>Matt Phillips &lt;mattp@cpan.org&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Randy Stauner &lt;randy@magnificent-tears.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

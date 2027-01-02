---
title: "Catalyst::Log(3)"
name: "catalyst-log"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-log/"
description: "Catalyst::Log – Catalyst Log Class"
---

<p>Catalyst::Log – Catalyst Log Class</p> <h2>SYNOPSIS</h2>
<pre><code>    $log = $c-&gt;log;
    $log-&gt;debug($message);
    $log-&gt;info($message);
    $log-&gt;warn($message);
    $log-&gt;error($message);
    $log-&gt;fatal($message);
    if ( $log-&gt;is_debug ) {
         # expensive debugging
    }</code></pre><p>See Catalyst.</p><h2>DESCRIPTION</h2>
<p>This module provides the default, simple logging functionality for Catalyst. If you want something different set &quot;$c-&gt;log&quot; in your application module, e.g.:</p>

<pre>    $c-&gt;log( MyLogger-&gt;new );
</pre>
<p>Your logging object is expected to provide the interface described here. Good alternatives to consider are Log::Log4Perl and Log::Dispatch.</p>
<p>If you want to be able to log arbitrary warnings, you can do something along the lines of</p>

<pre>    $SIG{__WARN__} = sub { MyApp-&gt;log-&gt;warn(@_); };
</pre>
<p>however this is (a) global, (b) hairy and (c) may have unexpected side effects. Don't say we didn't warn you.</p> <h2>LOG LEVELS</h2> <h3>debug</h3>
<pre>    $log-&gt;is_debug;
    $log-&gt;debug($message);
</pre> <h3>info</h3>
<pre>    $log-&gt;is_info;
    $log-&gt;info($message);
</pre> <h3>warn</h3>
<pre>    $log-&gt;is_warn;
    $log-&gt;warn($message);
</pre> <h3>error</h3>
<pre>    $log-&gt;is_error;
    $log-&gt;error($message);
</pre> <h3>fatal</h3>
<pre>    $log-&gt;is_fatal;
    $log-&gt;fatal($message);
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Constructor. Defaults to enable all levels unless levels are provided in arguments.</p>

<pre>    $log = Catalyst::Log-&gt;new;
    $log = Catalyst::Log-&gt;new( 'warn', 'error' );
</pre> <h3>level</h3>
<p>Contains a bitmask of the currently set log levels.</p> <h3>levels</h3>
<p>Set log levels</p>

<pre>    $log-&gt;levels( 'warn', 'error', 'fatal' );
</pre> <h3>enable</h3>
<p>Enable log levels</p>

<pre>    $log-&gt;enable( 'warn', 'error' );
</pre> <h3>disable</h3>
<p>Disable log levels</p>

<pre>    $log-&gt;disable( 'warn', 'error' );
</pre> <h3>is_debug</h3> <h3>is_error</h3> <h3>is_fatal</h3> <h3>is_info</h3> <h3>is_warn</h3>
<p>Is the log level active?</p> <h3>abort</h3>
<p>Should Catalyst emit logs for this request? Will be reset at the end of each request.</p>
<p>*NOTE* This method is not compatible with other log apis, so if you plan to use Log4Perl or another logger, you should call it like this:</p>

<pre>    $c-&gt;log-&gt;abort(1) if $c-&gt;log-&gt;can('abort');
</pre> <h3>autoflush</h3>
<p>When enabled (default), messages are written to the log immediately instead of queued until the end of the request.</p>
<p>This option, as well as &quot;abort&quot;, is provided for modules such as Catalyst::Plugin::Static::Simple to be able to programmatically suppress the output of log messages. By turning off &quot;autoflush&quot; (application-wide setting) and then setting the &quot;abort&quot; flag within a given request, all log messages for the given request will be suppressed. &quot;abort&quot; can still be set independently of turning off &quot;autoflush&quot;, however. It just means any messages sent to the log up until that point in the request will obviously still be emitted, since &quot;autoflush&quot; means they are written in real-time.</p>
<p>If you need to turn off autoflush you should do it like this (in your main app class):</p>

<pre>    after setup_finalize =&gt; sub {
      my $c = shift;
      $c-&gt;log-&gt;autoflush(0) if $c-&gt;log-&gt;can('autoflush');
    };
</pre> <h3>_send_to_log</h3>
<pre> $log-&gt;_send_to_log( @messages );
</pre>
<p>This protected method is what actually sends the log information to STDERR. You may subclass this module and override this method to get finer control over the log output.</p> <h3>psgienv $env</h3>
<pre>    $log-&gt;psgienv($env);
</pre>
<p>NOTE: This is not meant for public consumption.</p>
<p>Set the PSGI environment for this request. This ensures logs will be sent to the right place. If the environment has a &quot;psgix.logger&quot;, it will be used. If not, we will send logs to &quot;psgi.errors&quot; if that exists. As a last fallback, we will send to STDERR as before.</p> <h3>clear_psgi</h3>
<p>Clears the PSGI environment attributes set by &quot;psgienv&quot;.</p> <h3>meta</h3> <h2>SEE ALSO</h2>
<p>Catalyst.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>

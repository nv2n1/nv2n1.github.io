---
title: "Log::Any::Adapter::Syslog(3)"
name: "log-any-adapter-syslog"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-any-adapter-syslog/"
description: "Log::Any::Adapter::Syslog – Send Log::Any logs to syslog"
---

<p>Log::Any::Adapter::Syslog – Send Log::Any logs to syslog</p> <h2>VERSION</h2>
<p>version 1.720</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Any::Adapter 'Syslog';
    # ... or ...
    use Log::Any::Adapter;
    Log::Any::Adapter-&gt;set('Syslog');
    # You can override defaults:
    Log::Any::Adapter-&gt;set(
        'Syslog',
        # name defaults to basename($0)
        name     =&gt; 'my-name',
        # options default to "pid"
        options  =&gt; "pid,ndelay",
        # facility defaults to "local7"
        facility =&gt; "mail"
    );</code></pre><h2>DESCRIPTION</h2>
<p>Log::Any is a generic adapter for writing logging into Perl modules; this adapter use the Sys::Syslog module to direct that output into the OS's logging system (even on Windows).</p> <h2>CONFIGURATION</h2>
<p>&quot;Log::Any::Adapter::Syslog&quot; is designed to work out of the box with no configuration required; the defaults should be reasonably sensible.</p>
<p>You can override the default configuration by passing extra arguments to the &quot;Log::Any::Adapter&quot; method:</p>
<dl> 
<dt>name</dt> 
<dd>The <i>name</i> argument defaults to the basename of $0 if not supplied, and is inserted into each line sent to syslog to identify the source.</dd> 
<dt>options</dt> 
<dd>The <i>options</i> configure the behaviour of syslog; see Sys::Syslog for details. <p>The default is &quot;pid&quot;, which includes the PID of the current process after the process name:</p>  <pre>    example-process[2345]: something amazing!
    </pre> <p>The most likely addition to that is &quot;perror&quot; (non-POSIX) which causes syslog to also send a copy of all log messages to the controlling terminal of the process.</p> </dd> 
<dt>facility</dt> 
<dd>The <i>facility</i> determines where syslog sends your messages. The default is &quot;local7&quot;, which is not the most useful value ever, but is less bad than assuming the fixed facilities. <p>See Sys::Syslog and <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) for details on the available facilities.</p> </dd> 
<dt>log_level</dt> 
<dd>Minimum log level. All messages below the selected level will be silently discarded. Default is debug. <p>If LOG_LEVEL environment variable is set, it will be used instead. If TRACE environment variable is set to true, level will be set to 'trace'. If DEBUG environment variable is set to true, level will be set to 'debug'. If VERBOSE environment variable is set to true, level will be set to 'info'.If QUIET environment variable is set to true, level will be set to 'error'.</p> </dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Doug Bell &lt;preaction@cpan.org&gt;</li> <li>Daniel Pittman &lt;daniel@rimspace.net&gt;</li> <li>Stephen Thirlwall &lt;sdt@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Jonathan Swartz, David Golden, and Doug Bell.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

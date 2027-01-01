---
title: "AnyEvent::Log(3)"
name: "anyevent-log"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-log/"
description: "AnyEvent::Log – simple logging \"framework\""
---

<p>AnyEvent::Log – simple logging &quot;framework&quot;</p> <h2>SYNOPSIS</h2>
<p>Simple uses:</p><pre><code>   use AnyEvent;
   AE::log fatal =&gt; "No config found, cannot continue!"; # never returns
   AE::log alert =&gt; "The battery died!";
   AE::log crit  =&gt; "The battery is too hot!";
   AE::log error =&gt; "Division by zero attempted.";
   AE::log warn  =&gt; "Couldn't delete the file.";
   AE::log note  =&gt; "Attempted to create config, but config already exists.";
   AE::log info  =&gt; "File soandso successfully deleted.";
   AE::log debug =&gt; "the function returned 3";
   AE::log trace =&gt; "going to call function abc";</code></pre><p>Log level overview:</p><pre><code>   LVL NAME      SYSLOG   PERL  NOTE
    1  fatal     emerg    exit  system unusable, aborts program!
    2  alert                    failure in primary system
    3  critical  crit           failure in backup system
    4  error     err      die   non-urgent program errors, a bug
    5  warn      warning        possible problem, not necessarily error
    6  note      notice         unusual conditions
    7  info                     normal messages, no action required
    8  debug                    debugging messages for development
    9  trace                    copious tracing output</code></pre><p>"Complex" uses (for speed sensitive code, e.g. trace/debug messages):</p><pre><code>   use AnyEvent::Log;
   my $tracer = AnyEvent::Log::logger trace =&gt; \my $trace;
   $tracer-&gt;("i am here") if $trace;
   $tracer-&gt;(sub { "lots of data: " . Dumper $self }) if $trace;</code></pre><p>Configuration (also look at the EXAMPLES section):</p><pre><code>   # set default logging level to suppress anything below "notice"
   # i.e. enable logging at "notice" or above - the default is to
   # to not log anything at all.
   $AnyEvent::Log::FILTER-&gt;level ("notice");
   # set logging for the current package to errors and higher only
   AnyEvent::Log::ctx-&gt;level ("error");
   # enable logging for the current package, regardless of global logging level
   AnyEvent::Log::ctx-&gt;attach ($AnyEvent::Log::LOG);
   # enable debug logging for module some::mod and enable logging by default
   (AnyEvent::Log::ctx "some::mod")-&gt;level ("debug");
   (AnyEvent::Log::ctx "some::mod")-&gt;attach ($AnyEvent::Log::LOG);
   # send all critical and higher priority messages to syslog,
   # regardless of (most) other settings
   $AnyEvent::Log::COLLECT-&gt;attach (new AnyEvent::Log::Ctx
      level         =&gt; "critical",
      log_to_syslog =&gt; "user",
   );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a relatively simple &quot;logging framework&quot;. It doesn't attempt to be &quot;the&quot; logging solution or even &quot;a&quot; logging solution for AnyEvent - AnyEvent simply creates logging messages internally, and this module more or less exposes the mechanism, with some extra spiff to allow using it from other modules as well.</p>
<p>Remember that the default verbosity level is 4 (&quot;error&quot;), so only errors and more important messages will be logged, unless you set &quot;PERL_ANYEVENT_VERBOSE&quot; to a higher number before starting your program (&quot;AE_VERBOSE=5&quot; is recommended during development), or change the logging level at runtime with something like:</p>

<pre>   use AnyEvent::Log;
   $AnyEvent::Log::FILTER-&gt;level (&quot;info&quot;);
</pre>
<p>The design goal behind this module was to keep it simple (and small), but make it powerful enough to be potentially useful for any module, and extensive enough for the most common tasks, such as logging to multiple targets, or being able to log into a database.</p>
<p>The module is also usable before AnyEvent itself is initialised, in which case some of the functionality might be reduced.</p>
<p>The amount of documentation might indicate otherwise, but the runtime part of the module is still just below 300 lines of code.</p> <h2>LOGGING LEVELS</h2>
<p>Logging levels in this module range from 1 (highest priority) to 9 (lowest priority). Note that the lowest numerical value is the highest priority, so when this document says &quot;higher priority&quot; it means &quot;lower numerical value&quot;.</p>
<p>Instead of specifying levels by name you can also specify them by aliases:</p>

<pre>   LVL NAME      SYSLOG   PERL  NOTE
    1  fatal     emerg    exit  system unusable, aborts program!
    2  alert                    failure in primary system
    3  critical  crit           failure in backup system
    4  error     err      die   non-urgent program errors, a bug
    5  warn      warning        possible problem, not necessarily error
    6  note      notice         unusual conditions
    7  info                     normal messages, no action required
    8  debug                    debugging messages for development
    9  trace                    copious tracing output
</pre>
<p>As you can see, some logging levels have multiple aliases - the first one is the &quot;official&quot; name, the second one the &quot;syslog&quot; name (if it differs) and the third one the &quot;perl&quot; name, suggesting (only!) that you log &quot;die&quot; messages at &quot;error&quot; priority. The NOTE column tries to provide some rationale on how to chose a logging level.</p>
<p>As a rough guideline, levels 1..3 are primarily meant for users of the program (admins, staff), and are the only ones logged to STDERR by default. Levels 4..6 are meant for users and developers alike, while levels 7..9 are usually meant for developers.</p>
<p>You can normally only log a message once at highest priority level (1, &quot;fatal&quot;), because logging a fatal message will also quit the program - so use it sparingly :)</p>
<p>For example, a program that finds an unknown switch on the commandline might well use a fatal logging level to tell users about it - the &quot;system&quot; in this case would be the program, or module.</p>
<p>Some methods also offer some extra levels, such as 0, &quot;off&quot;, &quot;none&quot; or &quot;all&quot; - these are only valid for the methods that documented them.</p> <h2>LOGGING FUNCTIONS</h2>
<p>The following functions allow you to log messages. They always use the caller's package as a &quot;logging context&quot;. Also, the main logging function, &quot;log&quot;, is aliased to &quot;AnyEvent::log&quot; and &quot;AE::log&quot; when the &quot;AnyEvent&quot; module is loaded.</p>
<dl> 
<dt>AnyEvent::Log::log $level, $msg[, @args]</dt> 
<dd>Requests logging of the given $msg with the given log level, and returns true if the message was logged <i>somewhere</i>. <p>For loglevel &quot;fatal&quot;, the program will abort.</p> <p>If only a $msg is given, it is logged as-is. With extra @args, the $msg is interpreted as an sprintf format string.</p> <p>The $msg should not end with &quot;\n&quot;, but may if that is convenient for you. Also, multiline messages are handled properly.</p> <p>Last not least, $msg might be a code reference, in which case it is supposed to return the message. It will be called only then the message actually gets logged, which is useful if it is costly to create the message in the first place.</p> <p>This function takes care of saving and restoring $! and $@, so you don't have to.</p> <p>Whether the given message will be logged depends on the maximum log level and the caller's package. The return value can be used to ensure that messages or not &quot;lost&quot; - for example, when AnyEvent::Debug detects a runtime error it tries to log it at &quot;die&quot; level, but if that message is lost it simply uses warn.</p> <p>Note that you can (and should) call this function as &quot;AnyEvent::log&quot; or &quot;AE::log&quot;, without &quot;use&quot;-ing this module if possible (i.e. you don't need any additional functionality), as those functions will load the logging module on demand only. They are also much shorter to write.</p> <p>Also, if you optionally generate a lot of debug messages (such as when tracing some code), you should look into using a logger callback and a boolean enabler (see &quot;logger&quot;, below).</p> <p>Example: log something at error level.</p>  <pre>   AE::log error =&gt; &quot;something&quot;;
    </pre> <p>Example: use printf-formatting.</p>  <pre>   AE::log info =&gt; &quot;%5d %-10.10s %s&quot;, $index, $category, $msg;
    </pre> <p>Example: only generate a costly dump when the message is actually being logged.</p>  <pre>   AE::log debug =&gt; sub { require Data::Dump; Data::Dump::dump \%cache };
    </pre> </dd> 
<dt>$logger = AnyEvent::Log::logger $level[, \$enabled]</dt> 
<dd>Creates a code reference that, when called, acts as if the &quot;AnyEvent::Log::log&quot; function was called at this point with the given level. $logger is passed a $msg and optional @args, just as with the &quot;AnyEvent::Log::log&quot; function:  <pre>   my $debug_log = AnyEvent::Log::logger &quot;debug&quot;;
   $debug_log-&gt;(&quot;debug here&quot;);
   $debug_log-&gt;(&quot;%06d emails processed&quot;, 12345);
   $debug_log-&gt;(sub { $obj-&gt;as_string });
    </pre> <p>The idea behind this function is to decide whether to log before actually logging - when the &quot;logger&quot; function is called once, but the returned logger callback often, then this can be a tremendous speed win.</p> <p>Despite this speed advantage, changes in logging configuration will still be reflected by the logger callback, even if configuration changes <i>after</i> it was created.</p> <p>To further speed up logging, you can bind a scalar variable to the logger, which contains true if the logger should be called or not - if it is false, calling the logger can be safely skipped. This variable will be updated as long as $logger is alive.</p> <p>Full example:</p>  <pre>   # near the init section
   use AnyEvent::Log;
   my $debug_log = AnyEvent:Log::logger debug =&gt; \my $debug;
   # and later in your program
   $debug_log-&gt;(&quot;yo, stuff here&quot;) if $debug;
   $debug and $debug_log-&gt;(&quot;123&quot;);
    </pre> </dd> 
<dt>AnyEvent::Log::exact_time $on</dt> 
<dd>By default, &quot;AnyEvent::Log&quot; will use &quot;AE::now&quot;, i.e. the cached eventloop time, for the log timestamps. After calling this function with a true value it will instead resort to &quot;AE::time&quot;, i.e. fetch the current time on each log message. This only makes a difference for event loops that actually cache the time (such as EV or AnyEvent::Loop). <p>This setting can be changed at any time by calling this function.</p> <p>Since &quot;AnyEvent::Log&quot; has to work even before the AnyEvent has been initialised, this switch will also decide whether to use &quot;CORE::time&quot; or &quot;Time::HiRes::time&quot; when logging a message before AnyEvent becomes available.</p> </dd> 
<dt>AnyEvent::Log::format_time $timestamp</dt> 
<dd>Formats a timestamp as returned by &quot;AnyEvent-&gt;now&quot; or &quot;AnyEvent-&gt;time&quot; or many other functions in the same way as &quot;AnyEvent::Log&quot; does. <p>In your main program (as opposed to in your module) you can override the default timestamp display format by loading this module and then redefining this function.</p> <p>Most commonly, this function can be used in formatting callbacks.</p> </dd> 
<dt>AnyEvent::Log::default_format $time, $ctx, $level, $msg</dt> 
<dd>Format a log message using the given timestamp, logging context, log level and log message. <p>This is the formatting function used to format messages when no custom function is provided.</p> <p>In your main program (as opposed to in your module) you can override the default message format by loading this module and then redefining this function.</p> </dd> 
<dt><b>AnyEvent::Log::fatal_exit()</b></dt> 
<dd>This is the function that is called after logging a &quot;fatal&quot; log message. It must not return. <p>The default implementation simply calls &quot;exit 1&quot;.</p> <p>In your main program (as opposed to in your module) you can override the fatal exit function by loading this module and then redefining this function. Make sure you don't return.</p> </dd>
</dl> <h2>LOGGING CONTEXTS</h2>
<p>This module associates every log message with a so-called <i>logging</i> <i>context</i>, based on the package of the caller. Every perl package has its own logging context.</p>
<p>A logging context has three major responsibilities: filtering, logging and propagating the message.</p>
<p>For the first purpose, filtering, each context has a set of logging levels, called the log level mask. Messages not in the set will be ignored by this context (masked).</p>
<p>For logging, the context stores a formatting callback (which takes the timestamp, context, level and string message and formats it in the way it should be logged) and a logging callback (which is responsible for actually logging the formatted message and telling &quot;AnyEvent::Log&quot; whether it has consumed the message, or whether it should be propagated).</p>
<p>For propagation, a context can have any number of attached <i>slave</i> <i>contexts</i>. Any message that is neither masked by the logging mask nor masked by the logging callback returning true will be passed to all slave contexts.</p>
<p>Each call to a logging function will log the message at most once per context, so it does not matter (much) if there are cycles or if the message can arrive at the same context via multiple paths.</p> <h3>DEFAULTS</h3>
<p>By default, all logging contexts have an full set of log levels (&quot;all&quot;), a disabled logging callback and the default formatting callback.</p>
<p>Package contexts have the package name as logging title by default.</p>
<p>They have exactly one slave - the context of the &quot;parent&quot; package. The parent package is simply defined to be the package name without the last component, i.e. &quot;AnyEvent::Debug::Wrapped&quot; becomes &quot;AnyEvent::Debug&quot;, and &quot;AnyEvent&quot; becomes ... $AnyEvent::Log::COLLECT which is the exception of the rule - just like the &quot;parent&quot; of any single-component package name in Perl is &quot;main&quot;, the default slave of any top-level package context is $AnyEvent::Log::COLLECT.</p>
<p>Since perl packages form only an approximate hierarchy, this slave context can of course be removed.</p>
<p>All other (anonymous) contexts have no slaves and an empty title by default.</p>
<p>When the module is loaded it creates the $AnyEvent::Log::LOG logging context that simply logs everything via &quot;warn&quot;, without propagating anything anywhere by default. The purpose of this context is to provide a convenient place to override the global logging target or to attach additional log targets. It's not meant for filtering.</p>
<p>It then creates the $AnyEvent::Log::FILTER context whose purpose is to suppress all messages with priority higher than $ENV{PERL_ANYEVENT_VERBOSE}. It then attached the $AnyEvent::Log::LOG context to it. The purpose of the filter context is to simply provide filtering according to some global log level.</p>
<p>Finally it creates the top-level package context $AnyEvent::Log::COLLECT and attaches the $AnyEvent::Log::FILTER context to it, but otherwise leaves it at default config. Its purpose is simply to collect all log messages system-wide.</p>
<p>The hierarchy is then:</p>

<pre>   any package, eventually -&gt; $COLLECT -&gt; $FILTER -&gt; $LOG
</pre>
<p>The effect of all this is that log messages, by default, wander up to the $AnyEvent::Log::COLLECT context where all messages normally end up, from there to $AnyEvent::Log::FILTER where log messages with lower priority then $ENV{PERL_ANYEVENT_VERBOSE} will be filtered out and then to the $AnyEvent::Log::LOG context to be passed to &quot;warn&quot;.</p>
<p>This makes it easy to set a global logging level (by modifying $FILTER), but still allow other contexts to send, for example, their debug and trace messages to the $LOG target despite the global logging level, or to attach additional log targets that log messages, regardless of the global logging level.</p>
<p>It also makes it easy to modify the default warn-logger ($LOG) to something that logs to a file, or to attach additional logging targets (such as loggign to a file) by attaching it to $FILTER.</p> <h3>CREATING/FINDING/DESTROYING CONTEXTS</h3>
<dl> 
<dt>$ctx = AnyEvent::Log::ctx [$pkg]</dt> 
<dd>This function creates or returns a logging context (which is an object). <p>If a package name is given, then the context for that package is returned. If it is called without any arguments, then the context for the callers package is returned (i.e. the same context as a &quot;AE::log&quot; call would use).</p> <p>If &quot;undef&quot; is given, then it creates a new anonymous context that is not tied to any package and is destroyed when no longer referenced.</p> </dd> 
<dt>AnyEvent::Log::reset</dt> 
<dd>Resets all package contexts and recreates the default hierarchy if necessary, i.e. resets the logging subsystem to defaults, as much as possible. This process keeps references to contexts held by other parts of the program intact. <p>This can be used to implement config-file (re-)loading: before loading a configuration, reset all contexts.</p> </dd> 
<dt>$ctx = new AnyEvent::Log::Ctx methodname =&gt; param...</dt> 
<dd>This is a convenience constructor that makes it simpler to construct anonymous logging contexts. <p>Each key-value pair results in an invocation of the method of the same name as the key with the value as parameter, unless the value is an arrayref, in which case it calls the method with the contents of the array. The methods are called in the same order as specified.</p> <p>Example: create a new logging context and set both the default logging level, some slave contexts and a logging callback.</p>  <pre>   $ctx = new AnyEvent::Log::Ctx
      title   =&gt; &quot;dubious messages&quot;,
      level   =&gt; &quot;error&quot;,
      log_cb  =&gt; sub { print STDOUT shift; 0 },
      slaves  =&gt; [$ctx1, $ctx, $ctx2],
   ;
    </pre> </dd>
</dl> <h3>CONFIGURING A LOG CONTEXT</h3>
<p>The following methods can be used to configure the logging context.</p>
<dl> 
<dt>$ctx-&gt;title ([$new_title])</dt> 
<dd>Returns the title of the logging context - this is the package name, for package contexts, and a user defined string for all others. <p>If $new_title is given, then it replaces the package name or title.</p> </dd>
</dl>
<p><i>LOGGING LEVELS</i></p>
<p>The following methods deal with the logging level set associated with the log context.</p>
<p>The most common method to use is probably &quot;$ctx-&gt;level ($level)&quot;, which configures the specified and any higher priority levels.</p>
<p>All functions which accept a list of levels also accept the special string &quot;all&quot; which expands to all logging levels.</p>
<dl> 
<dt>$ctx-&gt;levels ($level[, $level...)</dt> 
<dd>Enables logging for the given levels and disables it for all others.</dd> 
<dt>$ctx-&gt;level ($level)</dt> 
<dd>Enables logging for the given level and all lower level (higher priority) ones. In addition to normal logging levels, specifying a level of 0 or &quot;off&quot; disables all logging for this level. <p>Example: log warnings, errors and higher priority messages.</p>  <pre>   $ctx-&gt;level (&quot;warn&quot;);
   $ctx-&gt;level (5); # same thing, just numeric
    </pre> </dd> 
<dt>$ctx-&gt;enable ($level[, $level...])</dt> 
<dd>Enables logging for the given levels, leaving all others unchanged.</dd> 
<dt>$ctx-&gt;disable ($level[, $level...])</dt> 
<dd>Disables logging for the given levels, leaving all others unchanged.</dd> 
<dt>$ctx-&gt;cap ($level)</dt> 
<dd>Caps the maximum priority to the given level, for all messages logged to, or passing through, this context. That is, while this doesn't affect whether a message is logged or passed on, the maximum priority of messages will be limited to the specified level - messages with a higher priority will be set to the specified priority. <p>Another way to view this is that &quot;-&gt;level&quot; filters out messages with a too low priority, while &quot;-&gt;cap&quot; modifies messages with a too high priority.</p> <p>This is useful when different log targets have different interpretations of priority. For example, for a specific command line program, a wrong command line switch might well result in a &quot;fatal&quot; log message, while the same message, logged to syslog, is likely <i>not</i> fatal to the system or syslog facility as a whole, but more likely a mere &quot;error&quot;.</p> <p>This can be modeled by having a stderr logger that logs messages &quot;as-is&quot; and a syslog logger that logs messages with a level cap of, say, &quot;error&quot;, or, for truly system-critical components, actually &quot;critical&quot;.</p> </dd>
</dl>
<p><i>SLAVE CONTEXTS</i></p>
<p>The following methods attach and detach another logging context to a logging context.</p>
<p>Log messages are propagated to all slave contexts, unless the logging callback consumes the message.</p>
<dl> 
<dt>$ctx-&gt;attach ($ctx2[, $ctx3...])</dt> 
<dd>Attaches the given contexts as slaves to this context. It is not an error to add a context twice (the second add will be ignored). <p>A context can be specified either as package name or as a context object.</p> </dd> 
<dt>$ctx-&gt;detach ($ctx2[, $ctx3...])</dt> 
<dd>Removes the given slaves from this context - it's not an error to attempt to remove a context that hasn't been added. <p>A context can be specified either as package name or as a context object.</p> </dd> 
<dt>$ctx-&gt;slaves ($ctx2[, $ctx3...])</dt> 
<dd>Replaces all slaves attached to this context by the ones given.</dd>
</dl>
<p><i>LOG TARGETS</i></p>
<p>The following methods configure how the logging context actually does the logging (which consists of formatting the message and printing it or whatever it wants to do with it).</p>
<dl> 
<dt>$ctx-&gt;log_cb ($cb-&gt;($str))</dt> 
<dd>Replaces the logging callback on the context (&quot;undef&quot; disables the logging callback). <p>The logging callback is responsible for handling formatted log messages (see &quot;fmt_cb&quot; below) - normally simple text strings that end with a newline (and are possibly multiline themselves).</p> <p>It also has to return true iff it has consumed the log message, and false if it hasn't. Consuming a message means that it will not be sent to any slave context. When in doubt, return 0 from your logging callback.</p> <p>Example: a very simple logging callback, simply dump the message to STDOUT and do not consume it.</p>  <pre>   $ctx-&gt;log_cb (sub { print STDERR shift; 0 });
    </pre> <p>You can filter messages by having a log callback that simply returns 1 and does not do anything with the message, but this counts as &quot;message being logged&quot; and might not be very efficient.</p> <p>Example: propagate all messages except for log levels &quot;debug&quot; and &quot;trace&quot;. The messages will still be generated, though, which can slow down your program.</p>  <pre>   $ctx-&gt;levels (&quot;debug&quot;, &quot;trace&quot;);
   $ctx-&gt;log_cb (sub { 1 }); # do not log, but eat debug and trace messages
    </pre> </dd> 
<dt>$ctx-&gt;fmt_cb ($fmt_cb-&gt;($timestamp, $orig_ctx, $level, $message))</dt> 
<dd>Replaces the formatting callback on the context (&quot;undef&quot; restores the default formatter). <p>The callback is passed the (possibly fractional) timestamp, the original logging context (object, not title), the (numeric) logging level and the raw message string and needs to return a formatted log message. In most cases this will be a string, but it could just as well be an array reference that just stores the values.</p> <p>If, for some reason, you want to use &quot;caller&quot; to find out more about the logger then you should walk up the call stack until you are no longer inside the &quot;AnyEvent::Log&quot; package.</p> <p>To implement your own logging callback, you might find the &quot;AnyEvent::Log::format_time&quot; and &quot;AnyEvent::Log::default_format&quot; functions useful.</p> <p>Example: format the message just as AnyEvent::Log would, by letting AnyEvent::Log do the work. This is a good basis to design a formatting callback that only changes minor aspects of the formatting.</p>  <pre>   $ctx-&gt;fmt_cb (sub {
      my ($time, $ctx, $lvl, $msg) = @_;
      AnyEvent::Log::default_format $time, $ctx, $lvl, $msg
   });
    </pre> <p>Example: format just the raw message, with numeric log level in angle brackets.</p>  <pre>   $ctx-&gt;fmt_cb (sub {
      my ($time, $ctx, $lvl, $msg) = @_;
      &quot;&lt;$lvl&gt;$msg\n&quot;
   });
    </pre> <p>Example: return an array reference with just the log values, and use &quot;PApp::SQL::sql_exec&quot; to store the message in a database.</p>  <pre>   $ctx-&gt;fmt_cb (sub { \@_ });
   $ctx-&gt;log_cb (sub {
      my ($msg) = @_;
      sql_exec &quot;insert into log (when, subsys, prio, msg) values (?, ?, ?, ?)&quot;,
               $msg-&gt;[0] + 0,
               &quot;$msg-&gt;[1]&quot;,
               $msg-&gt;[2] + 0,
               &quot;$msg-&gt;[3]&quot;;
      0
   });
    </pre> </dd> 
<dt>$ctx-&gt;log_to_warn</dt> 
<dd>Sets the &quot;log_cb&quot; to simply use &quot;CORE::warn&quot; to report any messages (usually this logs to STDERR).</dd> 
<dt>$ctx-&gt;log_to_file ($path)</dt> 
<dd>Sets the &quot;log_cb&quot; to log to a file (by appending), unbuffered. The function might return before the log file has been opened or created.</dd> 
<dt>$ctx-&gt;log_to_path ($path)</dt> 
<dd>Same as &quot;-&gt;log_to_file&quot;, but opens the file for each message. This is much slower, but allows you to change/move/rename/delete the file at basically any time. <p>Needless(?) to say, if you do not want to be bitten by some evil person calling &quot;chdir&quot;, the path should be absolute. Doesn't help with &quot;chroot&quot;, but hey...</p> </dd> 
<dt>$ctx-&gt;log_to_syslog ([$facility])</dt> 
<dd>Logs all messages via Sys::Syslog, mapping &quot;trace&quot; to &quot;debug&quot; and all the others in the obvious way. If specified, then the $facility is used as the facility (&quot;user&quot;, &quot;auth&quot;, &quot;local0&quot; and so on). The default facility is &quot;user&quot;. <p>Note that this function also sets a &quot;fmt_cb&quot; - the logging part requires an array reference with [$level, $str] as input.</p> </dd>
</dl>
<p><i>MESSAGE LOGGING</i></p>
<p>These methods allow you to log messages directly to a context, without going via your package context.</p>
<dl> 
<dt>$ctx-&gt;log ($level, $msg[, @params])</dt> 
<dd>Same as &quot;AnyEvent::Log::log&quot;, but uses the given context as log context. <p>Example: log a message in the context of another package.</p>  <pre>   (AnyEvent::Log::ctx &quot;Other::Package&quot;)-&gt;log (warn =&gt; &quot;heely bo&quot;);
    </pre> </dd> 
<dt>$logger = $ctx-&gt;logger ($level[, \$enabled])</dt> 
<dd>Same as &quot;AnyEvent::Log::logger&quot;, but uses the given context as log context.</dd>
</dl> <h2>CONFIGURATION VIA $ENV{PERL_ANYEVENT_LOG}</h2>
<p>Logging can also be configured by setting the environment variable &quot;PERL_ANYEVENT_LOG&quot; (or &quot;AE_LOG&quot;).</p>
<p>The value consists of one or more logging context specifications separated by &quot;:&quot; or whitespace. Each logging specification in turn starts with a context name, followed by &quot;=&quot;, followed by zero or more comma-separated configuration directives, here are some examples:</p>

<pre>   # set default logging level
   filter=warn
   # log to file instead of to stderr
   log=file=/tmp/mylog
   # log to file in addition to stderr
   log=+%file:%file=file=/tmp/mylog
   # enable debug log messages, log warnings and above to syslog
   filter=debug:log=+%warnings:%warnings=warn,syslog=LOG_LOCAL0
   # log trace messages (only) from AnyEvent::Debug to file
   AnyEvent::Debug=+%trace:%trace=only,trace,file=/tmp/tracelog
</pre>
<p>A context name in the log specification can be any of the following:</p>
<dl> 
<dt>&quot;collect&quot;, &quot;filter&quot;, &quot;log&quot;</dt> 
<dd>Correspond to the three predefined $AnyEvent::Log::COLLECT, &quot;AnyEvent::Log::FILTER&quot; and $AnyEvent::Log::LOG contexts.</dd> 
<dt>%name</dt> 
<dd>Context names starting with a &quot;%&quot; are anonymous contexts created when the name is first mentioned. The difference to package contexts is that by default they have no attached slaves. <p>This makes it possible to create new log contexts that can be referred to multiple times by name within the same log specification.</p> </dd> 
<dt>a perl package name</dt> 
<dd>Any other string references the logging context associated with the given Perl &quot;package&quot;. In the unlikely case where you want to specify a package context that matches on of the other context name forms, you can add a &quot;::&quot; to the package name to force interpretation as a package.</dd>
</dl>
<p>The configuration specifications can be any number of the following:</p>
<dl> 
<dt>&quot;stderr&quot;</dt> 
<dd>Configures the context to use Perl's &quot;warn&quot; function (which typically logs to &quot;STDERR&quot;). Works like &quot;log_to_warn&quot;.</dd> 
<dt>&quot;file=&quot;<i>path</i></dt> 
<dd>Configures the context to log to a file with the given path. Works like &quot;log_to_file&quot;.</dd> 
<dt>&quot;path=&quot;<i>path</i></dt> 
<dd>Configures the context to log to a file with the given path. Works like &quot;log_to_path&quot;.</dd> 
<dt>&quot;syslog&quot; or &quot;syslog=&quot;<i>expr</i></dt> 
<dd>Configures the context to log to syslog. If <i>expr</i> is given, then it is evaluated in the Sys::Syslog package, so you could use:  <pre>   log=syslog=LOG_LOCAL0
    </pre> </dd> 
<dt>&quot;nolog&quot;</dt> 
<dd>Configures the context to not log anything by itself, which is the default. Same as &quot;$ctx-&gt;log_cb (undef)&quot;.</dd> 
<dt>&quot;cap=&quot;<i>level</i></dt> 
<dd>Caps logging messages entering this context at the given level, i.e. reduces the priority of messages with higher priority than this level. The default is 0 (or &quot;off&quot;), meaning the priority will not be touched.</dd> 
<dt>0 or &quot;off&quot;</dt> 
<dd>Sets the logging level of the context to 0, i.e. all messages will be filtered out.</dd> 
<dt>&quot;all&quot;</dt> 
<dd>Enables all logging levels, i.e. filtering will effectively be switched off (the default).</dd> 
<dt>&quot;only&quot;</dt> 
<dd>Disables all logging levels, and changes the interpretation of following level specifications to enable the specified level only. <p>Example: only enable debug messages for a context.</p>  <pre>   context=only,debug
    </pre> </dd> 
<dt>&quot;except&quot;</dt> 
<dd>Enables all logging levels, and changes the interpretation of following level specifications to disable that level. Rarely used. <p>Example: enable all logging levels except fatal and trace (this is rather nonsensical).</p>  <pre>   filter=exept,fatal,trace
    </pre> </dd> 
<dt>&quot;level&quot;</dt> 
<dd>Enables all logging levels, and changes the interpretation of following level specifications to be &quot;that level or any higher priority message&quot;. This is the default. <p>Example: log anything at or above warn level.</p>  <pre>   filter=warn
   # or, more verbose
   filter=only,level,warn
    </pre> </dd> 
<dt>1..9 or a logging level name (&quot;error&quot;, &quot;debug&quot; etc.)</dt> 
<dd>A numeric loglevel or the name of a loglevel will be interpreted according to the most recent &quot;only&quot;, &quot;except&quot; or &quot;level&quot; directive. By default, specifying a logging level enables that and any higher priority messages.</dd> 
<dt>&quot;+&quot;<i>context</i></dt> 
<dd>Attaches the named context as slave to the context.</dd> 
<dt>&quot;+&quot;</dt> 
<dd>A lone &quot;+&quot; detaches all contexts, i.e. clears the slave list from the context. Anonymous (%name) contexts have no attached slaves by default, but package contexts have the parent context as slave by default. <p>Example: log messages from My::Module to a file, do not send them to the default log collector.</p>  <pre>   My::Module=+,file=/tmp/mymodulelog
    </pre> </dd>
</dl>
<p>Any character can be escaped by prefixing it with a &quot;\&quot; (backslash), as usual, so to log to a file containing a comma, colon, backslash and some spaces in the filename, you would do this:</p>

<pre>   PERL_ANYEVENT_LOG='log=file=/some\ \:file\ with\,\ \\-escapes'
</pre>
<p>Since whitespace (which includes newlines) is allowed, it is fine to specify multiple lines in &quot;PERL_ANYEVENT_LOG&quot;, e.g.:</p>

<pre>   PERL_ANYEVENT_LOG=&quot;
      filter=warn
      AnyEvent::Debug=+%trace
      %trace=only,trace,+log
   &quot; myprog
</pre>
<p>Also, in the unlikely case when you want to concatenate specifications, use whitespace as separator, as &quot;::&quot; will be interpreted as part of a module name, an empty spec with two separators:</p>

<pre>   PERL_ANYEVENT_LOG=&quot;$PERL_ANYEVENT_LOG MyMod=debug&quot;
</pre> <h2>EXAMPLES</h2>
<p>This section shows some common configurations, both as code, and as &quot;PERL_ANYEVENT_LOG&quot; string.</p>
<dl> 
<dt>Setting the global logging level.</dt> 
<dd>Either put &quot;PERL_ANYEVENT_VERBOSE=&quot;&lt;number&gt; into your environment before running your program, use &quot;PERL_ANYEVENT_LOG&quot; or modify the log level of the root context at runtime:  <pre>   PERL_ANYEVENT_VERBOSE=5 ./myprog
   PERL_ANYEVENT_LOG=log=warn
   $AnyEvent::Log::FILTER-&gt;level (&quot;warn&quot;);
    </pre> </dd> 
<dt>Append all messages to a file instead of sending them to STDERR.</dt> 
<dd>This is affected by the global logging level.  <pre>   $AnyEvent::Log::LOG-&gt;log_to_file ($path);
   PERL_ANYEVENT_LOG=log=file=/some/path
    </pre> </dd> 
<dt>Write all messages with priority &quot;error&quot; and higher to a file.</dt> 
<dd>This writes them only when the global logging level allows it, because it is attached to the default context which is invoked <i>after</i> global filtering.  <pre>   $AnyEvent::Log::FILTER-&gt;attach (
      new AnyEvent::Log::Ctx log_to_file =&gt; $path);
   PERL_ANYEVENT_LOG=filter=+%filelogger:%filelogger=file=/some/path
    </pre> <p>This writes them regardless of the global logging level, because it is attached to the toplevel context, which receives all messages <i>before</i> the global filtering.</p>  <pre>   $AnyEvent::Log::COLLECT-&gt;attach (
      new AnyEvent::Log::Ctx log_to_file =&gt; $path);
   PERL_ANYEVENT_LOG=%filelogger=file=/some/path:collect=+%filelogger
    </pre> <p>In both cases, messages are still written to STDERR.</p> </dd> 
<dt>Additionally log all messages with &quot;warn&quot; and higher priority to &quot;syslog&quot;, but cap at &quot;error&quot;.</dt> 
<dd>This logs all messages to the default log target, but also logs messages with priority &quot;warn&quot; or higher (and not filtered otherwise) to syslog facility &quot;user&quot;. Messages with priority higher than &quot;error&quot; will be logged with level &quot;error&quot;.  <pre>   $AnyEvent::Log::LOG-&gt;attach (
      new AnyEvent::Log::Ctx
         level  =&gt; &quot;warn&quot;,
         cap    =&gt; &quot;error&quot;,
         syslog =&gt; &quot;user&quot;,
   );
   PERL_ANYEVENT_LOG=log=+%syslog:%syslog=warn,cap=error,syslog
    </pre> </dd> 
<dt>Write trace messages (only) from AnyEvent::Debug to the default logging target(s).</dt> 
<dd>Attach the $AnyEvent::Log::LOG context to the &quot;AnyEvent::Debug&quot; context - this simply circumvents the global filtering for trace messages.  <pre>   my $debug = AnyEvent::Debug-&gt;AnyEvent::Log::ctx;
   $debug-&gt;attach ($AnyEvent::Log::LOG);
   PERL_ANYEVENT_LOG=AnyEvent::Debug=+log
    </pre> <p>This of course works for any package, not just AnyEvent::Debug, but assumes the log level for AnyEvent::Debug hasn't been changed from the default.</p> </dd>
</dl> <h2>ASYNCHRONOUS DISK I/O</h2>
<p>This module uses AnyEvent::IO to actually write log messages (in &quot;log_to_file&quot; and &quot;log_to_path&quot;), so it doesn't block your program when the disk is busy and a non-blocking AnyEvent::IO backend is available.</p> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://anyevent.schmorp.de
</pre>

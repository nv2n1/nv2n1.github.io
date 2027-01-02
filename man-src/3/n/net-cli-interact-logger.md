---
title: "Net::CLI::Interact::Logger(3)"
name: "net-cli-interact-logger"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cli-interact-logger/"
description: "Net::CLI::Interact::Logger – Per-instance multi-target logging, with categories"
---

<p>Net::CLI::Interact::Logger – Per-instance multi-target logging, with categories</p> <h2>SYNOPSIS</h2>
<pre><code> $logger-&gt;log($category, $level, @message);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a generic logging service, based on Log::Dispatch but with additional options and configuration. Log messages coming from your application are categorized, and each category can be enabled/disabled separately and have its own log level (i.e. &quot;emergency&quot; .. &quot;debug&quot;). High resolution timestamps can be added to log messages.</p> <h2>DEFAULT CONFIGURATION</h2>
<p>Being based on Log::Dispatch::Config, this logger can have multiple targets, each configured for independent level thresholds. The overall default configuration is to print log messages to the screen (console), with a minimum level of &quot;debug&quot;. Each category (see below) has its own log level as well.</p>
<p>Note that categories, as discussed below, are arbitrary so if a category is not explicitly enabled or disabled, it is assumed to be <b>disabled</b>. If you wish to invent a new category for your application, simply think of the name and begin to use it, with a $level and @message as above in the SYNOPSIS.</p> <h2>INTERFACE</h2> <h3>log( $category, $level, @message )</h3>
<p>The combination of category and level determine whether the the log messages are emitted to any of the log destinations. Destinations are set using the &quot;log_config&quot; method, and categories are configured using the &quot;log_flags&quot; method.</p>
<p>The @message list will be joined by a space character, and a newline appended if the last message doesn't contain one itself. Messages are prepended with the first character of their $category, and then indented proportionally to their $level.</p> <h3>log_config( \%config )</h3>
<p>A &quot;Log::Dispatch::Config&quot; configuration (hash ref), meaning multiple log targets may be specified with different minimum level thresholds. There is a default configuration which emits messages to your screen (console) with no minimum threshold:</p>

<pre> {
     dispatchers =&gt; ['screen'],
     screen =&gt; {
         class =&gt; 'Log::Dispatch::Screen',
         min_level =&gt; 'debug',
     },
 };
</pre> <h3>log_flags( \@categories | \%category_level_map )</h3>
<p>The user is expected to specify which log categories they are interested in, and at what levels. If a category is used in the application for logging but not specified, then it is deemed <b>disabled</b>. Hence, even though the default destination log level is &quot;debug&quot;, no messages are emitted until a category is enabled.</p>
<p>In the array reference form, the list should contain category names, and they will all be mapped to the &quot;error&quot; level:</p>

<pre> $logger-&gt;log_flags([qw/
     network
     disk
     io
     cpu
 /]);
</pre>
<p>In the hash reference form, the keys should be category names and the values log levels from the list below (ordered such that each level &quot;includes&quot; the levels <i>above</i>):</p>

<pre> emergency
 alert
 critical
 error
 warning
 notice
 info
 debug
</pre>
<p>For example:</p>

<pre> $logger-&gt;log_flags({
     network =&gt; 'info',
     disk    =&gt; 'debug',
     io      =&gt; 'critical',
     cpu     =&gt; 'debug',
 });
</pre>
<p>Messages at or above the specified level will be passed on to the &quot;Log::Dispatch&quot; target, which may then specify an overriding threshold.</p> <h3>&quot; Net::CLI::Interact-&quot;<b>default_log_categories()</b> &gt;&gt;</h3>
<p>Not a part of this class, but the only way to retrieve a list of the current log categories used in the Net::CLI::Interact distribution source. Does not take into account any log categories added by the user.</p> <h3>log_stamp( $boolean )</h3>
<p>Enable (the default) or disable the display of high resolution interval timestamps with each log message.</p> <h3>log_category( $boolean )</h3>
<p>Enable (the default) or disable the display of the first letters of the category name with each log message.</p> <h3>log_start( [$seconds, $microseconds] )</h3>
<p>Time of the start for generating a time interval when logging stamps. Defaults to the result of &quot;Time::HiRes::gettimeofday&quot; at the point the module is loaded, in list context.</p> <h3>would_log( $category, $level )</h3>
<p>Returns True if, according to the current &quot;log_flags&quot;, the given $category is enabled at or above the threshold of $level, otherwise returns False. Note that the &quot;Log::Dispatch&quot; targets maintain their own thresholds as well.</p>

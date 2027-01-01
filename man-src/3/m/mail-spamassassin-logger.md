---
title: "Mail::SpamAssassin::Logger(3)"
name: "mail-spamassassin-logger"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-logger/"
description: "Mail::SpamAssassin::Logger – SpamAssassin logging module"
---

<p>Mail::SpamAssassin::Logger – SpamAssassin logging module</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::SpamAssassin::Logger;
  $SIG{__WARN__} = sub {
    log_message("warn", $_[0]);
  };
  $SIG{__DIE__} = sub {
    log_message("error", $_[0])  if !$^S;
  };</code></pre><h2>METHODS</h2>
<dl> 
<dt>add_facilities(facilities)</dt> 
<dd>Enable debug logging for specific facilities. Each facility is the area of code to debug. Facilities can be specified as a hash reference (the key names are used), an array reference, an array, or a comma-separated scalar string. Facility names are case-sensitive. <p>If &quot;all&quot; is listed, then all debug facilities are implicitly enabled, except for those explicitly disabled. A facility name may be preceded by a &quot;no&quot; (case-insensitive), which explicitly disables it, overriding the &quot;all&quot;. For example: all,norules,noconfig,nodcc. When facility names are given as an ordered list (array or scalar, not a hash), the last entry applies, e.g. 'nodcc,dcc,dcc,noddc' is equivalent to 'nodcc'. Note that currently no facility name starts with a &quot;no&quot;, it is advised to keep this practice with newly added facility names to make life easier.</p> <p>Higher priority informational messages that are suitable for logging in normal circumstances are available with an area of &quot;info&quot;. Some very verbose messages require the facility to be specifically enabled (see &quot;would_log&quot; below).</p> </dd> 
<dt>log_message($level, @message)</dt> 
<dd>Log a message at a specific level. Levels are specified as strings: &quot;warn&quot;, &quot;error&quot;, &quot;info&quot;, and &quot;dbg&quot;. The first element of the message must be prefixed with a facility name followed directly by a colon.</dd> 
<dt>dbg(&quot;facility: message&quot;)</dt> 
<dd>This is used for all low priority debugging messages.</dd> 
<dt>info(&quot;facility: message&quot;)</dt> 
<dd>This is used for informational messages indicating a normal, but significant, condition. This should be infrequently called. These messages are typically logged when SpamAssassin is run as a daemon.</dd> 
<dt>add(method =&gt; 'syslog', socket =&gt; $socket, facility =&gt; $facility, escape =&gt; $escape)</dt> 
<dd>&quot;socket&quot; is the type the syslog (&quot;unix&quot; or &quot;inet&quot;). &quot;facility&quot; is the syslog facility (typically &quot;mail&quot;). <p>If optional &quot;escape&quot; is true, all non-ascii characters are escaped for safe output: backslashes change to \\ and non-ascii chars to \x{XX} or \x{XXXX} (Unicode). If not defined, pre-4.0 style sanitizing is used ( tr/\x09\x20\x00-\x1f/_/s ).</p> <p>Escape value can be overridden with environment variable &quot;SA_LOGGER_ESCAPE&quot;.</p> </dd> 
<dt>add(method =&gt; 'file', filename =&gt; $file, escape =&gt; $escape)</dt> 
<dd>&quot;filename&quot; is the name of the log file. &quot;escape&quot; works as described above.</dd> 
<dt>add(method =&gt; 'stderr', escape =&gt; $escape)</dt> 
<dd>No options are needed for stderr logging, just don't close stderr first. &quot;escape&quot; works as described above.</dd> 
<dt>remove(method)</dt> 
<dd>Remove a logging method. Only the method name needs to be passed as a scalar.</dd> 
<dt>would_log($level, $facility)</dt> 
<dd>Returns false if a message at the given level and with the given facility would not be logged. Returns 1 if a message at a given level and facility would be logged normally. Returns 2 if the facility was specifically enabled. <p>The facility argument is optional.</p> </dd> 
<dt><b>close_log()</b></dt> 
<dd>Close all logs.</dd>
</dl>

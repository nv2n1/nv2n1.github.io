---
title: "Paranoid::Log(3)"
name: "paranoid-log"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-log/"
description: "Paranoid::Log – Log Functions"
---

<p>Paranoid::Log – Log Functions</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/Log.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Paranoid::Log;
  $rv = startLogger($name, $mechanism, PL_WARN, PL_GE, { %options });
  $rv = stopLogger($name);
  $rv = plog($severity, $message);
  $rv = plverbosity(3);</code></pre><h2>DESCRIPTION</h2>
<p><b>Paranoid::Log</b> provides a logging and message distribution framework that's modeled heavily on <i>syslog</i>. It follows <i>syslog</i> in that it allows one to log messages at various levels of severity and have those messages distributed across multiple log mechanisms automatically. Within the Paranoid distribution itself it supports logging to files, STDERR, and named buffers. Additional modules exist on CPAN to allow for distribution to e-mail, syslog, and more. It is also relatively trivial to write your own log mechanism to work with this framework.</p> <h2>IMPORT LISTS</h2>
<p>This module exports the following symbols by default:</p>

<pre>    PL_DEBUG PL_INFO PL_NOTICE PL_WARN PL_ERR PL_CRIT
    PL_ALERT PL_EMERG PL_EQ PL_NE PL_GE PL_LE
    startLogger stopLogger plog plverbosity
</pre>
<p>The following specialized import lists also exist:</p>

<pre>    List        Members
    --------------------------------------------------------
    all         @defaults
</pre> <h2>LOGGING MECHANISMS</h2>
<p>Each logging mechanism is implemented as separate module consisting of non-exported functions that conform to a a consistent API. Each mechanism module must have the following functions:</p>

<pre>  Function        Description
  ------------------------------------------------------
  init            Called when module first loaded
  addLogger       Add a named instance of the mechanism
  delLogger       Removes a named instance of the mechanism
  logMsg          Logs the passed message
</pre>
<p>The <b>init</b> function is only called once -- the first time the module is used and accessed. No arguments are passed, and if unnecessary for a particular mechanism it can simply return a boolean true.</p>
<p>The <b>logMsg</b> function is used to actually pass a log message to the mechanism. It is called with a record hash based on the following template:</p>

<pre>        my %record  = (
            name      =&gt; $name,
            mechanism =&gt; $name,
            msgtime   =&gt; time,
            severity  =&gt; $level,
            scope     =&gt; $scope,
            message   =&gt; $message,
            options   =&gt; {},
            );
</pre>
<p>The options key will be a hash reference to any logger-specific options, should the mechanism require one.</p>
<p>The <b>addLogger</b> function is called whenever a logger is started. It is called with the logger record above, minus a message and msgtime.</p>
<p>The <b>delLogger</b> function is called whenevever a logger is stopped. It is called with the logger record above, minus a message and msgtime.</p>
<p>Please see the source for Paranoid::Logger::File for a simple example of a mechanism module.</p> <h2>SUBROUTINES/METHODS</h2> <h3>startLogger</h3>
<pre>  $rv = startLogger($name, $mechanism, PL_WARN, PL_GE, { %options });
</pre>
<p>This function enables the specified logging mechanism at the specified levels. Each mechanism (or permutation of) is associated with an arbitrary name. This name can be used to bypass log distribution and log only in the named mechanism.</p>
<p>If you have your own custom mechanism that complies with the Paranoid::Log calling conventions you can pass this the name of the module (for example, MyLog::Foo).</p>
<p>Log levels are modeled after syslog:</p>

<pre>  log level       description
  =====================================================
  PL_EMERG        system is unusable
  PL_ALERT        action must be taken immediately
  PL_CRIT         critical conditions
  PL_ERR          error conditions
  PL_WARN         warning conditions
  PL_NOTICE       normal but significant conditions
  PL_INFO         informational
  PL_DEBUG        debug-level messages
</pre>
<p>If omitted level defaults to <i>PL_NOTICE</i>.</p>
<p>Scope is defined with the following characters:</p>

<pre>  character       definition
  =====================================================
  PL_EQ           log only messages at this severity
  PL_GE           log only messages at this severity
                    or higher
  PL_LE           log only messages at this severity
                    or lower
  PL_NE           log at all levels but this severity
</pre>
<p>If omitted scope defaults to <i>PL_GE</i>.</p>
<p>Only the first two arguments are mandatory. What you put into the %options, and whether you need it at all, will depend on the mechanism you're using. The facilities provided directly by <b>Paranoid</b> are as follows:</p>

<pre>  mechanism        arguments
  =====================================================
  Stdout           none
  Stderr           none
  Buffer           bufferSize (optional)
  File             file, mode (optional), perm (optional),
                   syslog (optional)
  PDebug           none
</pre> <h3>stopLogger</h3>
<pre>  $rv = stopLogger($name);
</pre>
<p>Removes the specified logging mechanism from the configuration and re-initializes the distribution processor.</p> <h3>plog</h3>
<pre>  $rv = plog($severity, $message);
  # If the PDebug mechanism is enabled
  $rv = plog($severity, $message, @substitutions);
</pre>
<p>This call logs the passed message to all facilities enabled at the specified log level. If you have <b>PDebug</b> enabled as a mechanism this function can also provide an equivalent sprintf functionality using the additional arguments, and that processed output will be shared with all other mechanisms that are enabled.</p>
<p><b>NOTE:</b> <i>PDebug</i> support is meant to be a convenience to unify both normal logging and the Paranoid::Debug::pdebug <b>STDERR</b> tracing mechanism. That said, note than enabling it means that <b>all</b> log messages are passed to pdebug, since it has its own mechanism for deciding what gets sent to <b>STDERR</b> or not.</p>
<p><i>PDebug</i> support may not make sense for if your logging and debug output can't be neatly lined up with the syslog-styled severities.</p> <h3>plverbosity</h3>
<pre>    $rv = plverbosity($level);
</pre>
<p>This function provides a simpler way to enable <b>Stdout</b>/<b>Stderr</b> logging to the appropriate level, if you consider <b>PL_DEBUG</b> to <b>PL_NOTICE</b> to be normal operation messages appropriate for <b>STDOUT</b> messages, and <b>PL_WARN</b> through <b>PL_EMERG</b> to be error messages appropriate for <b>STDERR</b>.</p>
<p>This is primarily a convenience function for those simple, non-interactive programs/functions that need support varying levels of verbosity for the console. From that perspective, it will be assumed that all user notifications would be simple one-line messages.</p>
<p><b>NOTE:</b> <i>PL_EMERG</i> and <i>PL_ALERT</i> are always enabled if you use this function. Any error messages that should always be printed to the console regardless of verbosity settings should be sent to one of those two levels. The remaining levels (<i>PL_WARN</i> through <i>PL_CRIT</i>) will be optionally enabled, just like <i>PL_DEBUG</i>&gt; through <i>PL_NOTICE</i>.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd> 
<dt>o</dt> 
<dd>Paranoid::Input</dd> 
<dt>o</dt> 
<dd>Paranoid::Module</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example provides the following behavior: debug messages go to a file, notice &amp; above messages go to syslog, and critical and higher messages also go to console and e-mail.</p>

<pre>  # Set up the logging facilities
  startLogger(&quot;debug-log&quot;, &quot;File&quot;, PL_DEBUG, PL_GE,
    { file =&gt; '/var/log/myapp-debug.log' });
  startLogger(&quot;console-err&quot;, &quot;Stderr&quot;, PL_CRIT, PL_GE);
  # This goes only to the debug log
  plog(PL_DEBUG, &quot;Starting application&quot;);
  # Again, only the debug log
  plog(PL_NOTICE, &quot;Uh, something happened...&quot;);
  # This goes to STDERR and the debug log
  plog(PL_EMERG, &quot;Ack! &lt;choke... silence&gt;&quot;);
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>o</dt> 
<dd>Paranoid::Log::Buffer</dd> 
<dt>o</dt> 
<dd>Paranoid::Log::File</dd>
</dl>  <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is free software. Similar to Perl, you can redistribute it and/or modify it under the terms of either:</p>

<pre>  a)     the GNU General Public License
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt; as published by the 
         Free Software Foundation &lt;http://www.fsf.org/&gt;; either version 1
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt;, or any later version
         &lt;https://www.gnu.org/licenses/license-list.html#GNUGPL&gt;, or
  b)     the Artistic License 2.0
         &lt;https://opensource.org/licenses/Artistic-2.0&gt;,
</pre>
<p>subject to the following additional term: No trademark rights to &quot;Paranoid&quot; have been or are conveyed under any of the above licenses. However, &quot;Paranoid&quot; may be used fairly to describe this unmodified software, in good faith, but not as a trademark.</p>
<p>(c) 2005 - 2020, Arthur Corliss (corliss@digitalmages.com) (tm) 2008 - 2020, Paranoid Inc. (www.paranoid.com)</p>

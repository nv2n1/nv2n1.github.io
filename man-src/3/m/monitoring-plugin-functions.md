---
title: "Monitoring::Plugin::Functions(3)"
name: "monitoring-plugin-functions"
section: "3"
letter: "m"
url: "/docs/linux/man/3-monitoring-plugin-functions/"
description: "Monitoring::Plugin::Functions – functions to simplify the creation of Nagios plugins"
---

<p>Monitoring::Plugin::Functions – functions to simplify the creation of Nagios plugins</p> <h2>SYNOPSIS</h2>
<pre><code>    # Constants OK, WARNING, CRITICAL, and UNKNOWN exported by default
    use Monitoring::Plugin::Functions;
    # plugin_exit( CODE, $message ) - exit with error code CODE,
    # and message "PLUGIN CODE - $message"
    plugin_exit( CRITICAL, $critical_error ) if $critical_error;
    plugin_exit( WARNING, $warning_error )   if $warning_error;
    plugin_exit( OK, $result );
    # plugin_die( $message, [$CODE] ) - just like plugin_exit(),
    # but CODE is optional, defaulting to UNKNOWN
    do_something()
      or plugin_die("do_something() failed horribly");
    do_something_critical()
      or plugin_die("do_something_critical() failed", CRITICAL);
    # check_messages - check a set of message arrays, returning a
    # CODE and/or a result message
    $code = check_messages(critical =&gt; \@crit, warning =&gt; \@warn);
    ($code, $message) = check_messages(
      critical =&gt; \@crit, warning =&gt; \@warn,
      ok =&gt; \@ok );
    # get_shortname - return the default short name for this plugin
    #   (as used by plugin_exit/die; not exported by default)
    $shortname = get_shortname();</code></pre><h2>DESCRIPTION</h2>
<p>This module is part of the Monitoring::Plugin family, a set of modules for simplifying the creation of Nagios plugins. This module exports convenience functions for the class methods provided by Monitoring::Plugin. It is intended for those who prefer a simpler functional interface, and who do not need the additional functionality of Monitoring::Plugin.</p> <h3>EXPORTS</h3>
<p>Nagios status code constants are exported by default:</p>

<pre>    OK
    WARNING
    CRITICAL
    UNKNOWN
    DEPENDENT
</pre>
<p>as are the following functions:</p>

<pre>    plugin_exit
    plugin_die
    check_messages
</pre>
<p>The following variables and functions are exported only on request:</p>

<pre>    %ERRORS
    %STATUS_TEXT
    get_shortname
    max_state
    max_state_alt
</pre> <h3>FUNCTIONS</h3>
<p>The following functions are supported:</p>
<dl> 
<dt>plugin_exit( &lt;CODE&gt;, $message )</dt> 
<dd>Exit with return code CODE, and a standard nagios message of the form &quot;PLUGIN CODE - $message&quot;.</dd> 
<dt>plugin_die( $message, [CODE] )</dt> 
<dd>Same as <b>plugin_exit()</b>, except that CODE is optional, defaulting to UNKNOWN. NOTE: exceptions are not raised by default to calling code. Set $_use_die flag if this functionality is required (see test code).</dd> 
<dt>check_messages( critical =&gt; \@crit, warning =&gt; \@warn )</dt> 
<dd>Convenience function to check a set of message arrays and return an appropriate nagios return code and/or a result message. Returns only a return code in scalar context; returns a return code and an error message in list context i.e.  <pre>    # Scalar context
    $code = check_messages(critical =&gt; \@crit, warning =&gt; \@warn);
    # List context
    ($code, $msg) = check_messages(critical =&gt; \@crit, warning =&gt; \@warn);
    </pre> <p><b>check_messages()</b> accepts the following named arguments:</p> </dd>
</dl> <dl> 
<dt>critical =&gt; ARRAYREF</dt> 
<dd>An arrayref of critical error messages - <b>check_messages()</b> returns CRITICAL if this arrayref is non-empty. Mandatory.</dd> 
<dt>warning =&gt; ARRAYREF</dt> 
<dd>An arrayref of warning error messages - <b>check_messages()</b> returns WARNING if this arrayref is non-empty ('critical' is checked first). Mandatory.</dd> 
<dt>ok =&gt; ARRAYREF | SCALAR</dt> 
<dd>An arrayref of informational messages (or a single scalar message), used in list context if both the 'critical' and 'warning' arrayrefs are empty. Optional.</dd> 
<dt>join =&gt; SCALAR</dt> 
<dd>A string used to join the relevant array to generate the message string returned in list context i.e. if the 'critical' array @crit is non-empty, check_messages would return:  <pre>    join( $join, @crit )
    </pre> <p>as the result message. Optional; default: ' ' (space).</p> </dd> 
<dt>join_all =&gt; SCALAR</dt> 
<dd>By default, only one set of messages are joined and returned in the result message i.e. if the result is CRITICAL, only the 'critical' messages are included in the result; if WARNING, only the 'warning' messages are included; if OK, the 'ok' messages are included (if supplied) i.e. the default is to return an 'errors-only' type message. <p>If join_all is supplied, however, it will be used as a string to join the resultant critical, warning, and ok messages together i.e. all messages are joined and returned.</p> </dd>
</dl> 
<dl> 
<dt>get_shortname</dt> 
<dd>Return the default shortname used for this plugin i.e. the first token reported by plugin_exit/plugin_die. The default is basically  <pre>    uc basename( $ENV{PLUGIN_NAME} || $ENV{NAGIOS_PLUGIN} || $0 )
    </pre> <p>with any leading 'CHECK_' and trailing file suffixes removed.</p> <p>get_shortname is not exported by default, so must be explicitly imported.</p> </dd> 
<dt>max_state(@a)</dt> 
<dd>Returns the worst state in the array. Order is: CRITICAL, WARNING, OK, UNKNOWN, DEPENDENT <p>The typical usage of max_state is to initialise the state as UNKNOWN and use it on the result of various test. If no test were performed successfully the state will still be UNKNOWN.</p> </dd> 
<dt>max_state_alt(@a)</dt> 
<dd>Returns the worst state in the array. Order is: CRITICAL, WARNING, UNKNOWN, DEPENDENT, OK <p>This is a true definition of a max state (OK last) and should be used if the internal tests performed can return UNKNOWN.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Monitoring::Plugin; the nagios plugin developer guidelines at https://www.monitoring-plugins.org/doc/guidelines.html.</p> <h2>AUTHOR</h2>
<p>This code is maintained by the Monitoring Plugin Development Team: see https://monitoring-plugins.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2014 by Monitoring Plugin Team Copyright (C) 2006-2014 by Nagios Plugin Development Team</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

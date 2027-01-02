---
title: "Log::Agent::Driver(3)"
name: "log-agent-driver"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-driver/"
description: "Log::Agent::Driver – ancestor class for all Log::Agent drivers"
---

<p>Log::Agent::Driver – ancestor class for all Log::Agent drivers</p> <h2>SYNOPSIS</h2>
<pre><code> @Log::Agent::Driver::XXX::ISA = qw(Log::Agent::Driver);</code></pre><h2>DESCRIPTION</h2>
<p>The Log::Agent::Driver class is the root class from which all Log::Agent drivers inherit. It is a <i>deferred</i> class, meaning that it cannot be instantiated directly. All the deferred routines need to be implemented by its heirs to form a valid driver.</p>
<p>A <i>deferred</i> routine is a routine whose signature and semantics (pre and post conditions, formally) are specified, but not implemented. It allows specification of high-level processings in terms of them, thereby factorizing common code in the ancestors without loosing specialization benefits.</p> <h2>DRIVER LIST</h2>
<p>The following drivers are currently fully implemented:</p>
<dl> 
<dt>Log::Agent::Driver::Default</dt> 
<dd>This is the default driver which remaps to simple <b>print()</b>, <b>warn()</b> and <b>die()</b> Perl calls.</dd> 
<dt>Log::Agent::Driver::File</dt> 
<dd>This driver redirects logs to files. Each logging channel may go to a dedicated file.</dd> 
<dt>Log::Agent::Driver::Silent</dt> 
<dd>Silence all the <b>logxxx()</b> routines.</dd> 
<dt>Log::Agent::Driver::Syslog</dt> 
<dd>This driver redirects logs to the <b>syslogd</b>(8) daemon, which will then handle the dispatching to various logfiles, based on its own configuration.</dd>
</dl> <h2>INTERFACE</h2>
<p>You need not read this section if you're only <b>using</b> Log::Agent. However, if you wish to <b>implement</b> another driver, then you should probably read it a few times.</p>
<p>The following routines are <b>deferred</b> and therefore need to be defined by the heir:</p>
<dl> 
<dt>channel_eq($chan1, $chan2)</dt> 
<dd>Returns true when both channels $chan1 and $chan2 send their output to the same place. The purpose is not to have a 100% accurate comparison, which is almost impossible for the Log::Agent::Driver::File driver, but to reasonably detect similarities to avoid duplicating messages to the same output when Carp::Datum is installed and activated.</dd> 
<dt>write($channel, $priority, $logstring)</dt> 
<dd>Emit the log entry held in $logstring, at priority $priority and through the specified $channel name. A trailing &quot;\n&quot; is to be added if needed, but the $logstring should not already have one. <p>The $channel name is just a string, and it is up to the driver to map that name to an output device using its own configuration information. The generic <b>logxxx()</b> routines use only &quot;error&quot;, &quot;output&quot; or &quot;debug&quot; for channel names.</p> <p>The $priority entry is assumed to have passed through the <b>map_pri()</b> routine, which by default returns an empty string (only the Log::Agent::Driver::Syslog driver needs a priority, for now). Ignore if you don't need that, or redefine <b>map_pri()</b>.</p> <p>The $logstring may not really be a plain string. It can actually be a Log::Agent::Message object with an overloaded stringification routine, so the illusion should be complete.</p> </dd> 
<dt>make</dt> 
<dd>This is the creation routine. Its signature varies for each driver, naturally.</dd> 
<dt>prefix_msg($str)</dt> 
<dd>Prefix the log message string (a Log::Agent::Message object) with driver-specific information (like the configured prefix, the PID of the process, etc...). <p>Must return the prefixed string, either as a Log::Agent::Message object or as a plain string. This means you may use normal string operations on the $str variable and let the overloaded stringification perform its magic. Or you may return the $str parameter without modification.</p> <p>There is no default implementation here because this is too driver-specific to choose one good default. And I like making things explicit sometimes.</p> </dd>
</dl>
<p>The following routines are implemented in terms of <b>write()</b>, <b>map_pri()</b> and <b>prefix_msg()</b>. The default implementation may need to be redefined for performance or tuning reasons, but simply defining the deferred routines above should bring a reasonable behaviour.</p>
<p>As an example, here is the default <b>logsay()</b> implementation, which uses the <b>emit()</b> wrapper (see below):</p>

<pre>    sub logsay {
        my $self = shift;
        my ($str) = @_;
        $self-&gt;emit('output', 'notice', $str);
    }
</pre>
<p>Yes, we do show the gory details in a manpage, but inheriting from a class is not for the faint of heart, and requires getting acquainted with the implementation, most of the time.</p>
<p>The order is not alphabetical here but by increased level of severity (as expected, anyway):</p>
<dl> 
<dt>logwrite($channel, $priority, $level, $str)</dt> 
<dd>Log message to the given channel, at the specified priority/level, obtained through a call to <b>map_pri()</b>.</dd> 
<dt>logsay($str)</dt> 
<dd>Log message to the &quot;output&quot; channel, at the &quot;notice&quot; priority.</dd> 
<dt>logwarn($str)</dt> 
<dd>Log warning to the &quot;error&quot; channel at the &quot;warning&quot; priority.</dd> 
<dt>logxcarp($offset, $str)</dt> 
<dd>Log warning to the &quot;error&quot; channel at the &quot;warning&quot; priority, from the perspective of the caller. An additional $offset stack frames are skipped to find the caller (added to the hardwired fixed offset imposed by the overall Log::Agent architecture).</dd> 
<dt>logerr($str)</dt> 
<dd>Log error to the &quot;error&quot; channel at the &quot;error&quot; priority.</dd> 
<dt>logdie($str)</dt> 
<dd>Log fatal error to the &quot;error&quot; channel at the &quot;critical&quot; priority and then call <b>die()</b> with &quot;$str\n&quot; as argument.</dd> 
<dt>logxcroak($offset, $str)</dt> 
<dd>Log a fatal error, from the perspective of the caller. The error is logged to the &quot;error&quot; channel at the &quot;critical&quot; priority and then <b>Carp::croak()</b> is called with &quot;$str\n&quot; as argument. An additional $offset stack frames are skipped to find the caller (added to the hardwired fixed offset imposed by the overall Log::Agent architecture).</dd> 
<dt>logconfess($str)</dt> 
<dd>Confess a fatal error. The error is logged to the &quot;error&quot; channel at the &quot;critical&quot; priority and then <b>Carp::confess()</b> is called with &quot;$str\n&quot; as argument.</dd> 
<dt>logcluck($str)</dt> 
<dd>Emit a warning with a backtrace. The message is logged to the &quot;error&quot; channel at the &quot;warning&quot; priority.</dd>
</dl>
<p>The following routines have a default implementation but may be redefined for specific drivers:</p>
<dl> 
<dt>emit($channel, $prio, $str)</dt> 
<dd>This is a convenient wrapper that calls:  <pre> write($channel, $self-&gt;priority($prio), $self-&gt;prefix_msg($str))
    </pre> <p>using dynamic binding.</p> </dd> 
<dt>map_pri($priority, $level)</dt> 
<dd>Converts a (&quot;priority&quot;, level) tuple to a single priority token suitable for <b>emit()</b>. By default, returns an empty string, which is OK only when <b>emit()</b> does not care!</dd>
</dl>
<p>The following routine is <b>frozen</b>. There is no way in Perl to freeze a routine, i.e. to explicitly forbid any redefinition, so this is an informal notification:</p>
<dl> 
<dt>priority($priority)</dt> 
<dd>This routine returns the proper priority for <b>emit()</b> for each of the following strings: &quot;critical&quot;, &quot;error&quot;, &quot;warning&quot; and &quot;notice&quot;, which are the hardwired priority strings, as documented above. <p>It derives a logging level from the $priority given and then returns the result of:</p>  <pre>    map_pri($priority, $level);
    </pre> <p>Therefore, only <b>map_pri()</b> should be redefined.</p> </dd>
</dl>
<p>Finally, the following initialization routine is provided: to record the</p>
<dl> 
<dt>_init($prefix, $penalty)</dt> 
<dd>Records the &quot;prefix&quot; attribute, as well as the Carp &quot;penalty&quot; (amount of extra stack frames to skip). Should be called in the constructor of all the drivers.</dd>
</dl> <h2>AUTHORS</h2>
<p>Originally written by Raphael Manfredi &lt;Raphael_Manfredi@pobox.com&gt;, currently maintained by Mark Rogaski &lt;mrogaski@cpan.org&gt;.</p> <h2>LICENSE</h2>
<pre>  Copyright (C) 1999 Raphael Manfredi.
  Copyright (C) 2002 Mark Rogaski; all rights reserved.
</pre>
<p>See <b>Log::Agent</b>(3) or the README file included with the distribution for license information.</p> <h2>SEE ALSO</h2>
<p><b>Log::Agent</b>(3), <b>Log::Agent::Driver::Default</b>(3), <b>Log::Agent::Driver::File</b>(3), <b>Log::Agent::Driver::Fork</b>(3), <b>Log::Agent::Driver::Silent</b>(3), <b>Log::Agent::Driver::Syslog</b>(3), <b>Carp::Datum</b>(3).</p>

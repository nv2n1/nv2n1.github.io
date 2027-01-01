---
title: "Unix::Syslog(3)"
name: "unix-syslog"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unix-syslog/"
description: "Unix::Syslog – Perl interface to the UNIX syslog(3) calls"
---

<p>Unix::Syslog – Perl interface to the UNIX <a href="/docs/linux/man/3-syslog/">syslog</a>(3) calls</p> <h2>SYNOPSIS</h2>
<pre><code> use Unix::Syslog qw(:macros);  # Syslog macros
 use Unix::Syslog qw(:subs);    # Syslog functions
 openlog $ident, $option, $facility;
 syslog $priority, $format, @formatargs;
 closelog;
 $oldmask = setlogmask $mask_priority;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an interface to the system logger <b>syslogd</b>(8) via Perl's XSUBs. The implementation attempts to resemble the native libc-functions of your system, so that anyone being familiar with <i>syslog.h</i> should be able to use this module right away.</p>
<p>In contrary to <b>Sys::Syslog</b>(3), this modules does not open a network connection to send the messages. This can help you to avoid opening security holes in your computer (see &quot;FAQ&quot;).</p>
<p>The subs imported by the tag &quot;macros&quot; are simply wrappers around the most important &quot;#defines&quot; in your system's C header file <i>syslog.h</i>. The macros return integer values that are used to specify options, facilities and priorities in a more or less portable way. They also provide general information about your local syslog mechanism. Check <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) and your local <i>syslog.h</i> for information about the macros, options and facilities available on your system.</p>
<p>The following functions are provided:</p>
<dl> 
<dt>openlog $ident, $option, $facility</dt> 
<dd>opens a connection to the system logger. <i>$ident</i><i></i> is an identifier string that <b>syslogd</b>(8) prints into every message. It usually equals the process name. <i></i><i>$option</i><i></i> is an integer value that is the result of ORed options. <i></i><i>$facility</i><i></i> is an integer value that specifies the part of the system the message should be associated with (e.g. kernel message, mail subsystem).</dd> 
<dt>syslog $priority, $format, @formatargs</dt> 
<dd>Generates a log message and passes it to the system logger. If syslog() is called without calling openlog() first, probably system dependent default values will be used as arguments for an implicit call to openlog(). <p><i>$priority</i><i></i> is an integer value that specifies the priority of the message. Alternatively <i></i><i>$priority</i><i></i> can be the ORed value of a priority and a facility. In that case a previously selected facility will be overridden.</p> <p>In the case that syslog() is called without calling openlog() first and <i>priority</i> does not specify both a priority <i>and</i> a facility, a default facility will be used. This behaviour is most likely system dependent and the user should not rely on any particular value in that case.</p> <p><i>$format</i><i></i> is a format string in the style of <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3). Additionally to the usual printf directives %m can be specified in the string. It will be replaced implicitly by the contents of the Perl variable $! ($ERRNO). <i></i><i>@formatargs</i><i></i> is a list of values that the format directives will be replaced with subsequently.</p> </dd> 
<dt>closelog</dt> 
<dd>closes the connection to the system logger.</dd> 
<dt>setlogmask $mask_priority</dt> 
<dd>sets the priority mask and returns the old mask. Logging is enabled for the priorities indicated by the bits in the mask that are set and is disabled where the bits are not set. Macros are provided to specify valid and portable arguments to setlogmask(). Usually the default log mask allows all messages to be logged.</dd> 
<dt>priorityname $priority</dt> 
<dd>returns a string containing the name of <i>$priority</i><i></i> as string. If this functionality has not been enabled at installation, the function returns <i>undef</i>.</dd> 
<dt>facilityname $facility</dt> 
<dd>returns a string containing the name of <i>$facility</i><i></i> as string. If this functionality has not been enabled at installation, the function returns <i>undef</i>.</dd>
</dl>
<p><b>NOTE</b>: The behaviour of this module is system dependent. It is highly recommended to consult your system manual for available macros and the behaviour of the provided functions.</p> <h2>RETURN VALUES</h2>
<p>The functions <b>openlog()</b>, <b>syslog()</b> and <b>closelog()</b> return the undefined value. The function setlogmask returns the previous mask value.</p> <h2>EXAMPLES</h2>
<p>Open a channel to syslogd specifying an identifier (usually the process name) some options and the facility: <br/> &quot;openlog &quot;test.pl&quot;, LOG_PID | LOG_PERROR, LOG_LOCAL7;&quot;</p>
<p>Generate log message of specified priority using a printf-type formatted string: <br/> &quot;syslog LOG_INFO, &quot;This is message number %d&quot;, 42;&quot;</p>
<p>Set log priority mask to block all messages but those of priority &quot;LOG_DEBUG&quot;: <br/> &quot;$oldmask = setlogmask(LOG_MASK(LOG_DEBUG))&quot;</p>
<p>Set log priority mask to block all messages with a higher priority than &quot;LOG_ERR&quot;: <br/> &quot;$oldmask = setlogmask(LOG_UPTO(LOG_ERR))&quot;</p>
<p>Close channel to syslogd: <br/> &quot;closelog;&quot;</p> <h2>FAQ</h2>
<dl> 
<dt>1.</dt> 
<dd>What is the benefit of using this module instead of Sys::Syslog? <p>Sys::Syslog always opens a network connection to the syslog service. At least on Linux systems this may lead to some trouble, because</p> </dd>
</dl> <ul> <li>Linux syslogd (from package sysklogd) does not listen to the network by default. Most people working on stand-alone machines (including me) didn't see any reason why to enable this option. Others didn't enable it for security reasons. <p>OS-independent, some sysadmins may run a firewall on their network that blocks connections to port 514/udp.</p> </li> <li>By default Linux syslogd doesn't forward messages which have already already received from the network to other log hosts. There are reasons not to enable this option unless it is really necessary. Looping messages resulting from a misconfiguration may break down your (log-)system.</li>
</ul> <p>Peter Stamfest &lt;peter.stamfest@eunet.at&gt; pointed out some other advantages of Unix::Syslog, I didn't came across my self.</p>
<ul> <li>LOG_PERROR works.</li> <li>works with perl -Tw without warnings and problems due to tainted data as it is the case for Sys::Syslog in some special applications. [Especially when running a script as root]</li>
</ul> 
<dl> 
<dt>2.</dt> 
<dd>Well, is there any reason to use Sys::Syslog any longer? <p>Yes! In contrary to Unix::Syslog, Sys::Syslog works even if you don't have a syslog daemon running on your system as long as you are connected to a log host via a network and have access to the <i>syslog.h</i> header file of your log host to generate the initial files for Sys::Syslog (see <b>Sys::Syslog</b>(3) for details). Unix::Syslog only logs to your local syslog daemon which in turn may be configured to distribute the message over the network.</p> </dd> 
<dt>3.</dt> 
<dd>Are calls to the functions provided by Unix::Syslog compatible to those of Sys::Syslog? <p>Currently not. Sys::Syslog requires strings to specify many of the arguments to the functions, while Unix::Syslog uses numeric constants accessed via macros as defined in <i>syslog.h</i>. Although the strings used by Sys::Syslog are also defined in <i>syslog.h</i>, it seems that most people got used to the numeric arguments. I will implement the string based calls if there are enough people (<i>$min_people</i><i></i> &gt; 10**40) complaining about the lack of compatibility.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b>Sys::Syslog</b>(3), <b>syslogd</b>(8), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Marcus Harnisch &lt;marcus.harnisch@gmx.net&gt;</p>

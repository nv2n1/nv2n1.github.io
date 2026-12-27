---
title: "Sys::Syslog(3)"
name: "sys-syslog"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-syslog/"
description: "Sys::Syslog – Perl interface to the UNIX syslog(3) calls"
---

<p>Sys::Syslog – Perl interface to the UNIX <a href="/docs/linux/man/3-syslog/">syslog</a>(3) calls</p> <h2>VERSION</h2>
<p>This is the documentation of version 0.36</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sys::Syslog;                        # all except setlogsock()
    use Sys::Syslog qw(:standard :macros);  # standard functions &amp; macros
    openlog($ident, $logopt, $facility);    # don't forget this
    syslog($priority, $format, @args);
    $oldmask = setlogmask($mask_priority);
    closelog();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sys::Syslog&quot; is an interface to the UNIX <a href="/docs/linux/man/3-syslog/">syslog</a>(3) program. Call syslog() with a string priority and a list of printf() args just like <a href="/docs/linux/man/3-syslog/">syslog</a>(3).</p> <h2>EXPORTS</h2>
<p>&quot;Sys::Syslog&quot; exports the following &quot;Exporter&quot; tags:</p>
<ul> <li>&quot;:standard&quot; exports the standard <a href="/docs/linux/man/3-syslog/">syslog</a>(3) functions:  <pre>    openlog closelog setlogmask syslog
    </pre> </li> <li>&quot;:extended&quot; exports the Perl specific functions for <a href="/docs/linux/man/3-syslog/">syslog</a>(3):  <pre>    setlogsock
    </pre> </li> <li>&quot;:macros&quot; exports the symbols corresponding to most of your <a href="/docs/linux/man/3-syslog/">syslog</a>(3) macros and the LOG_UPTO() and LOG_MASK() functions. See &quot;CONSTANTS&quot; for the supported constants and their meaning.</li>
</ul>
<p>By default, &quot;Sys::Syslog&quot; exports the symbols from the &quot;:standard&quot; tag.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>openlog($ident, </b><b>$logopt</b><b>, </b><b>$facility</b><b>)</b></dt> 
<dd>Opens the syslog. $ident is prepended to every message. $logopt contains zero or more of the options detailed below. $facility specifies the part of the system to report about, for example &quot;LOG_USER&quot; or &quot;LOG_LOCAL0&quot;: see &quot;Facilities&quot; for a list of well-known facilities, and your <a href="/docs/linux/man/3-syslog/">syslog</a>(3) documentation for the facilities available in your system. Check &quot;SEE ALSO&quot; for useful links. Facility can be given as a string or a numeric macro. <p>This function will croak if it can't connect to the syslog daemon.</p> <p>Note that openlog() now takes three arguments, just like <a href="/docs/linux/man/3-openlog/">openlog</a>(3).</p> <p><b>You should use </b><b>openlog()</b><b> before calling </b><b>syslog()</b><b>.</b></p> <p><b>Options</b></p> </dd>
</dl> <ul> <li>&quot;cons&quot; - This option is ignored, since the failover mechanism will drop down to the console automatically if all other media fail.</li> <li>&quot;ndelay&quot; - Open the connection immediately (normally, the connection is opened when the first message is logged).</li> <li>&quot;noeol&quot; - When set to true, no end of line character (&quot;\n&quot;) will be appended to the message. This can be useful for some syslog daemons. Added in &quot;Sys::Syslog&quot; 0.29.</li> <li>&quot;nofatal&quot; - When set to true, openlog() and syslog() will only emit warnings instead of dying if the connection to the syslog can't be established. Added in &quot;Sys::Syslog&quot; 0.15.</li> <li>&quot;nonul&quot; - When set to true, no &quot;NUL&quot; character (&quot;\0&quot;) will be appended to the message. This can be useful for some syslog daemons. Added in &quot;Sys::Syslog&quot; 0.29.</li> <li>&quot;nowait&quot; - Don't wait for child processes that may have been created while logging the message. (The GNU C library does not create a child process, so this option has no effect on Linux.)</li> <li>&quot;perror&quot; - Write the message to standard error output as well to the system log. Added in &quot;Sys::Syslog&quot; 0.22.</li> <li>&quot;pid&quot; - Include PID with each message.</li>
</ul> <p><b>Examples</b></p>
<p>Open the syslog with options &quot;ndelay&quot; and &quot;pid&quot;, and with facility &quot;LOCAL0&quot;:</p>

<pre>    openlog($name, &quot;ndelay,pid&quot;, &quot;local0&quot;);
</pre>
<p>Same thing, but this time using the macro corresponding to &quot;LOCAL0&quot;:</p>

<pre>    openlog($name, &quot;ndelay,pid&quot;, LOG_LOCAL0);
</pre> <dl> 
<dt><b>syslog($priority, </b><b>$message</b><b>)</b></dt> 
 
<dt><b>syslog($priority, </b><b>$format</b><b>, </b><b>@args</b><b>)</b></dt> 
<dd>If $priority permits, logs $message or &quot;sprintf($format, @args)&quot; with the addition that %m in $message or $format is replaced with &quot;$!&quot; (the latest error message). <p>$priority can specify a level, or a level and a facility. Levels and facilities can be given as strings or as macros. When using the &quot;eventlog&quot; mechanism, priorities &quot;DEBUG&quot; and &quot;INFO&quot; are mapped to event type &quot;informational&quot;, &quot;NOTICE&quot; and &quot;WARNING&quot; to &quot;warning&quot; and &quot;ERR&quot; to &quot;EMERG&quot; to &quot;error&quot;.</p> <p>If you didn't use openlog() before using syslog(), syslog() will try to guess the $ident by extracting the shortest prefix of $format that ends in a &quot;:&quot;.</p> <p><b>Examples</b></p>  <pre>    # informational level
    syslog(&quot;info&quot;, $message);
    syslog(LOG_INFO, $message);
    # information level, Local0 facility
    syslog(&quot;info|local0&quot;, $message);
    syslog(LOG_INFO|LOG_LOCAL0, $message);
    </pre> </dd>
</dl> <dl> 
<dt><b>Note</b></dt> 
<dd>&quot;Sys::Syslog&quot; version v0.07 and older passed the $message as the formatting string to sprintf() even when no formatting arguments were provided. If the code calling syslog() might execute with older versions of this module, make sure to call the function as &quot;syslog($priority, &quot;%s&quot;, $message)&quot; instead of &quot;syslog($priority, $message)&quot;. This protects against hostile formatting sequences that might show up if $message contains tainted data.</dd>
</dl> 
<dl> 
<dt><b>setlogmask($mask_priority)</b></dt> 
<dd>Sets the log mask for the current process to $mask_priority and returns the old mask. If the mask argument is 0, the current log mask is not modified. See &quot;Levels&quot; for the list of available levels. You can use the LOG_UPTO() function to allow all levels up to a given priority (but it only accept the numeric macros as arguments). <p><b>Examples</b></p> <p>Only log errors:</p>  <pre>    setlogmask( LOG_MASK(LOG_ERR) );
    </pre> <p>Log everything except informational messages:</p>  <pre>    setlogmask( ~(LOG_MASK(LOG_INFO)) );
    </pre> <p>Log critical messages, errors and warnings:</p>  <pre>    setlogmask( LOG_MASK(LOG_CRIT)
              | LOG_MASK(LOG_ERR)
              | LOG_MASK(LOG_WARNING) );
    </pre> <p>Log all messages up to debug:</p>  <pre>    setlogmask( LOG_UPTO(LOG_DEBUG) );
    </pre> </dd> 
<dt><b>setlogsock()</b></dt> 
<dd>Sets the socket type and options to be used for the next call to openlog() or syslog(). Returns true on success, &quot;undef&quot; on failure. <p>Being Perl-specific, this function has evolved along time. It can currently be called as follow:</p> </dd>
</dl> <ul> <li>setlogsock($sock_type)</li> <li>&quot;setlogsock($sock_type, $stream_location)&quot; (added in Perl 5.004_02)</li> <li>&quot;setlogsock($sock_type, $stream_location, $sock_timeout)&quot; (added in &quot;Sys::Syslog&quot; 0.25)</li> <li>setlogsock(\%options) (added in &quot;Sys::Syslog&quot; 0.28)</li>
</ul> <p>The available options are:</p>
<ul> <li>&quot;type&quot; - equivalent to $sock_type, selects the socket type (or &quot;mechanism&quot;). An array reference can be passed to specify several mechanisms to try, in the given order.</li> <li>&quot;path&quot; - equivalent to $stream_location, sets the stream location. Defaults to standard Unix location, or &quot;_PATH_LOG&quot;.</li> <li>&quot;timeout&quot; - equivalent to $sock_timeout, sets the socket timeout in seconds. Defaults to 0 on all systems except Mac OS X where it is set to 0.25 sec.</li> <li>&quot;host&quot; - sets the hostname to send the messages to. Defaults to the local host.</li> <li>&quot;port&quot; - sets the TCP or UDP port to connect to. Defaults to the first standard syslog port available on the system.</li>
</ul> <p>The available mechanisms are:</p>
<ul> <li>&quot;native&quot; - use the native C functions from your <a href="/docs/linux/man/3-syslog/">syslog</a>(3) library (added in &quot;Sys::Syslog&quot; 0.15).</li> <li>&quot;eventlog&quot; - send messages to the Win32 events logger (Win32 only; added in &quot;Sys::Syslog&quot; 0.19).</li> <li>&quot;tcp&quot; - connect to a TCP socket, on the &quot;syslog/tcp&quot; or &quot;syslogng/tcp&quot; service. See also the &quot;host&quot;, &quot;port&quot; and &quot;timeout&quot; options.</li> <li>&quot;udp&quot; - connect to a UDP socket, on the &quot;syslog/udp&quot; service. See also the &quot;host&quot;, &quot;port&quot; and &quot;timeout&quot; options.</li> <li>&quot;inet&quot; - connect to an INET socket, either TCP or UDP, tried in that order. See also the &quot;host&quot;, &quot;port&quot; and &quot;timeout&quot; options.</li> <li>&quot;unix&quot; - connect to a UNIX domain socket (in some systems a character special device). The name of that socket is given by the &quot;path&quot; option or, if omitted, the value returned by the &quot;_PATH_LOG&quot; macro (if your system defines it), <i>/dev/log</i> or <i>/dev/conslog</i>, whichever is writable.</li> <li>&quot;stream&quot; - connect to the stream indicated by the &quot;path&quot; option, or, if omitted, the value returned by the &quot;_PATH_LOG&quot; macro (if your system defines it), <i>/dev/log</i> or <i>/dev/conslog</i>, whichever is writable. For example Solaris and IRIX system may prefer &quot;stream&quot; instead of &quot;unix&quot;.</li> <li>&quot;pipe&quot; - connect to the named pipe indicated by the &quot;path&quot; option, or, if omitted, to the value returned by the &quot;_PATH_LOG&quot; macro (if your system defines it), or <i>/dev/log</i> (added in &quot;Sys::Syslog&quot; 0.21). HP-UX is a system which uses such a named pipe.</li> <li>&quot;console&quot; - send messages directly to the console, as for the &quot;cons&quot; option of openlog().</li>
</ul> <p>The default is to try &quot;native&quot;, &quot;tcp&quot;, &quot;udp&quot;, &quot;unix&quot;, &quot;pipe&quot;, &quot;stream&quot;, &quot;console&quot;. Under systems with the Win32 API, &quot;eventlog&quot; will be added as the first mechanism to try if &quot;Win32::EventLog&quot; is available.</p>
<p>Giving an invalid value for $sock_type will &quot;croak&quot;.</p>
<p><b>Examples</b></p>
<p>Select the UDP socket mechanism:</p>

<pre>    setlogsock(&quot;udp&quot;);
</pre>
<p>Send messages using the TCP socket mechanism on a custom port:</p>

<pre>    setlogsock({ type =&gt; &quot;tcp&quot;, port =&gt; 2486 });
</pre>
<p>Send messages to a remote host using the TCP socket mechanism:</p>

<pre>    setlogsock({ type =&gt; &quot;tcp&quot;, host =&gt; $loghost });
</pre>
<p>Try the native, UDP socket then UNIX domain socket mechanisms:</p>

<pre>    setlogsock([&quot;native&quot;, &quot;udp&quot;, &quot;unix&quot;]);
</pre>
<dl> 
<dt><b>Note</b></dt> 
<dd>Now that the &quot;native&quot; mechanism is supported by &quot;Sys::Syslog&quot; and selected by default, the use of the setlogsock() function is discouraged because other mechanisms are less portable across operating systems. Authors of modules and programs that use this function, especially its cargo-cult form setlogsock(&quot;unix&quot;), are advised to remove any occurrence of it unless they specifically want to use a given mechanism (like TCP or UDP to connect to a remote host).</dd>
</dl> 
<dl> 
<dt><b>closelog()</b></dt> 
<dd>Closes the log file and returns true on success.</dd>
</dl> <h2>THE RULES OF SYS::SYSLOG</h2>
<p><i>The First Rule of Sys::Syslog is:</i> You do not call &quot;setlogsock&quot;.</p>
<p><i>The Second Rule of Sys::Syslog is:</i> You <b>do not</b> call &quot;setlogsock&quot;.</p>
<p><i>The Third Rule of Sys::Syslog is:</i> The program crashes, &quot;die&quot;s, calls &quot;closelog&quot;, the log is over.</p>
<p><i>The Fourth Rule of Sys::Syslog is:</i> One facility, one priority.</p>
<p><i>The Fifth Rule of Sys::Syslog is:</i> One log at a time.</p>
<p><i>The Sixth Rule of Sys::Syslog is:</i> No &quot;syslog&quot; before &quot;openlog&quot;.</p>
<p><i>The Seventh Rule of Sys::Syslog is:</i> Logs will go on as long as they have to.</p>
<p><i>The Eighth, and Final Rule of Sys::Syslog is:</i> If this is your first use of Sys::Syslog, you must read the doc.</p> <h2>EXAMPLES</h2>
<p>An example:</p>

<pre>    openlog($program, 'cons,pid', 'user');
    syslog('info', '%s', 'this is another test');
    syslog('mail|warning', 'this is a better test: %d', time);
    closelog();
    syslog('debug', 'this is the last test');
</pre>
<p>Another example:</p>

<pre>    openlog(&quot;$program $$&quot;, 'ndelay', 'user');
    syslog('notice', 'fooprogram: this is really done');
</pre>
<p>Example of use of %m:</p>

<pre>    $! = 55;
    syslog('info', 'problem was %m');   # %m == $! in syslog(3)
</pre>
<p>Log to UDP port on $remotehost instead of logging locally:</p>

<pre>    setlogsock(&quot;udp&quot;, $remotehost);
    openlog($program, 'ndelay', 'user');
    syslog('info', 'something happened over here');
</pre> <h2>CONSTANTS</h2> <h3>Facilities</h3>
<ul> <li>&quot;LOG_AUDIT&quot; - audit daemon (IRIX); falls back to &quot;LOG_AUTH&quot;</li> <li>&quot;LOG_AUTH&quot; - security/authorization messages</li> <li>&quot;LOG_AUTHPRIV&quot; - security/authorization messages (private)</li> <li>&quot;LOG_CONSOLE&quot; - &quot;/dev/console&quot; output (FreeBSD); falls back to &quot;LOG_USER&quot;</li> <li>&quot;LOG_CRON&quot; - clock daemons (<b>cron</b> and <b>at</b>)</li> <li>&quot;LOG_DAEMON&quot; - system daemons without separate facility value</li> <li>&quot;LOG_FTP&quot; - FTP daemon</li> <li>&quot;LOG_KERN&quot; - kernel messages</li> <li>&quot;LOG_INSTALL&quot; - installer subsystem (Mac OS X); falls back to &quot;LOG_USER&quot;</li> <li>&quot;LOG_LAUNCHD&quot; - launchd - general bootstrap daemon (Mac OS X); falls back to &quot;LOG_DAEMON&quot;</li> <li>&quot;LOG_LFMT&quot; - logalert facility; falls back to &quot;LOG_USER&quot;</li> <li>&quot;LOG_LOCAL0&quot; through &quot;LOG_LOCAL7&quot; - reserved for local use</li> <li>&quot;LOG_LPR&quot; - line printer subsystem</li> <li>&quot;LOG_MAIL&quot; - mail subsystem</li> <li>&quot;LOG_NETINFO&quot; - NetInfo subsystem (Mac OS X); falls back to &quot;LOG_DAEMON&quot;</li> <li>&quot;LOG_NEWS&quot; - USENET news subsystem</li> <li>&quot;LOG_NTP&quot; - NTP subsystem (FreeBSD, NetBSD); falls back to &quot;LOG_DAEMON&quot;</li> <li>&quot;LOG_RAS&quot; - Remote Access Service (VPN / PPP) (Mac OS X); falls back to &quot;LOG_AUTH&quot;</li> <li>&quot;LOG_REMOTEAUTH&quot; - remote authentication/authorization (Mac OS X); falls back to &quot;LOG_AUTH&quot;</li> <li>&quot;LOG_SECURITY&quot; - security subsystems (firewalling, etc.) (FreeBSD); falls back to &quot;LOG_AUTH&quot;</li> <li>&quot;LOG_SYSLOG&quot; - messages generated internally by <b>syslogd</b></li> <li>&quot;LOG_USER&quot; (default) - generic user-level messages</li> <li>&quot;LOG_UUCP&quot; - UUCP subsystem</li>
</ul> <h3>Levels</h3>
<ul> <li>&quot;LOG_EMERG&quot; - system is unusable</li> <li>&quot;LOG_ALERT&quot; - action must be taken immediately</li> <li>&quot;LOG_CRIT&quot; - critical conditions</li> <li>&quot;LOG_ERR&quot; - error conditions</li> <li>&quot;LOG_WARNING&quot; - warning conditions</li> <li>&quot;LOG_NOTICE&quot; - normal, but significant, condition</li> <li>&quot;LOG_INFO&quot; - informational message</li> <li>&quot;LOG_DEBUG&quot; - debug-level message</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Invalid argument passed to setlogsock&quot;</dt> 
<dd><b>(F)</b> You gave setlogsock() an invalid value for $sock_type.</dd> 
<dt>&quot;eventlog passed to setlogsock, but no Win32 API available&quot;</dt> 
<dd><b>(W)</b> You asked setlogsock() to use the Win32 event logger but the operating system running the program isn't Win32 or does not provides Win32 compatible facilities.</dd> 
<dt>&quot;no connection to syslog available&quot;</dt> 
<dd><b>(F)</b> syslog() failed to connect to the specified socket.</dd> 
<dt>&quot;stream passed to setlogsock, but %s is not writable&quot;</dt> 
<dd><b>(W)</b> You asked setlogsock() to use a stream socket, but the given path is not writable.</dd> 
<dt>&quot;stream passed to setlogsock, but could not find any device&quot;</dt> 
<dd><b>(W)</b> You asked setlogsock() to use a stream socket, but didn't provide a path, and &quot;Sys::Syslog&quot; was unable to find an appropriate one.</dd> 
<dt>&quot;tcp passed to setlogsock, but tcp service unavailable&quot;</dt> 
<dd><b>(W)</b> You asked setlogsock() to use a TCP socket, but the service is not available on the system.</dd> 
<dt>&quot;syslog: expecting argument %s&quot;</dt> 
<dd><b>(F)</b> You forgot to give syslog() the indicated argument.</dd> 
<dt>&quot;syslog: invalid level/facility: %s&quot;</dt> 
<dd><b>(F)</b> You specified an invalid level or facility.</dd> 
<dt>&quot;syslog: too many levels given: %s&quot;</dt> 
<dd><b>(F)</b> You specified too many levels.</dd> 
<dt>&quot;syslog: too many facilities given: %s&quot;</dt> 
<dd><b>(F)</b> You specified too many facilities.</dd> 
<dt>&quot;syslog: level must be given&quot;</dt> 
<dd><b>(F)</b> You forgot to specify a level.</dd> 
<dt>&quot;udp passed to setlogsock, but udp service unavailable&quot;</dt> 
<dd><b>(W)</b> You asked setlogsock() to use a UDP socket, but the service is not available on the system.</dd> 
<dt>&quot;unix passed to setlogsock, but path not available&quot;</dt> 
<dd><b>(W)</b> You asked setlogsock() to use a UNIX socket, but &quot;Sys::Syslog&quot; was unable to find an appropriate an appropriate device.</dd>
</dl> <h2>HISTORY</h2>
<p>&quot;Sys::Syslog&quot; is a core module, part of the standard Perl distribution since 1990. At this time, modules as we know them didn't exist, the Perl library was a collection of <i>.pl</i> files, and the one for sending syslog messages with was simply <i>lib/syslog.pl</i>, included with Perl 3.0. It was converted as a module with Perl 5.0, but had a version number only starting with Perl 5.6. Here is a small table with the matching Perl and &quot;Sys::Syslog&quot; versions.</p>

<pre>    Sys::Syslog     Perl
    -----------     ----
       undef        5.0.0 ~ 5.5.4
       0.01         5.6.*
       0.03         5.8.0
       0.04         5.8.1, 5.8.2, 5.8.3
       0.05         5.8.4, 5.8.5, 5.8.6
       0.06         5.8.7
       0.13         5.8.8
       0.22         5.10.0
       0.27         5.8.9, 5.10.1 ~ 5.14.*
       0.29         5.16.*
       0.32         5.18.*
       0.33         5.20.*
       0.33         5.22.*
</pre> <h2>SEE ALSO</h2> <h3>Other modules</h3>
<p>Log::Log4perl - Perl implementation of the Log4j API</p>
<p>Log::Dispatch - Dispatches messages to one or more outputs</p>
<p>Log::Report - Report a problem, with exceptions and language support</p> <h3>Manual Pages</h3>
<p><b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3)</p>
<p>SUSv3 issue 6, IEEE Std 1003.1, 2004 edition, &lt;http://www.opengroup.org/onlinepubs/000095399/basedefs/syslog.h.html&gt;</p>
<p>GNU C Library documentation on syslog, &lt;http://www.gnu.org/software/libc/manual/html_node/Syslog.html&gt;</p>
<p>FreeBSD documentation on syslog, &lt;https://www.freebsd.org/cgi/man.cgi?query=syslog&gt;</p>
<p>Solaris 11 documentation on syslog, &lt;https://docs.oracle.com/cd/E53394_01/html/E54766/syslog-3c.html&gt;</p>
<p>Mac OS X documentation on syslog, &lt;http://developer.apple.com/documentation/Darwin/Reference/ManPages/man3/syslog.3.html&gt;</p>
<p>IRIX documentation on syslog, &lt;http://nixdoc.net/man-pages/IRIX/man3/syslog.3c.html&gt;</p>
<p>AIX 5L 5.3 documentation on syslog, &lt;http://publib.boulder.ibm.com/infocenter/pseries/v5r3/index.jsp?topic=/com.ibm.aix.basetechref/doc/basetrf2/syslog.htm&gt;</p>
<p>HP-UX 11i documentation on syslog, &lt;http://docs.hp.com/en/B2355-60130/syslog.3C.html&gt;</p>
<p>Tru64 documentation on syslog, &lt;http://nixdoc.net/man-pages/Tru64/man3/syslog.3.html&gt;</p>
<p>Stratus VOS 15.1, &lt;http://stratadoc.stratus.com/vos/15.1.1/r502-01/wwhelp/wwhimpl/js/html/wwhelp.htm?context=r502-01&amp;file=ch5r502-01bi.html&gt;</p> <h3>RFCs</h3>
<p><i>RFC 3164 - The BSD syslog Protocol</i>, &lt;http://www.faqs.org/rfcs/rfc3164.html&gt; -- Please note that this is an informational RFC, and therefore does not specify a standard of any kind.</p>
<p><i>RFC 3195 - Reliable Delivery for syslog</i>, &lt;http://www.faqs.org/rfcs/rfc3195.html&gt;</p> <h3>Articles</h3>
<p><i>Syslogging with Perl</i>, &lt;http://lexington.pm.org/meetings/022001.html&gt;</p> <h3>Event Log</h3>
<p>Windows Event Log, &lt;http://msdn.microsoft.com/library/default.asp?url=/library/en-us/wes/wes/windows_event_log.asp&gt;</p> <h2>AUTHORS &amp; ACKNOWLEDGEMENTS</h2>
<p>Tom Christiansen &lt;<i>tchrist (at) perl.com</i>&gt; and Larry Wall &lt;<i>larry (at) wall.org</i>&gt;.</p>
<p>UNIX domain sockets added by Sean Robinson &lt;<i>robinson_s (at) sc.maricopa.edu</i>&gt; with support from Tim Bunce &lt;<i>Tim.Bunce (at) ig.co.uk</i>&gt; and the &quot;perl5-porters&quot; mailing list.</p>
<p>Dependency on <i>syslog.ph</i> replaced with XS code by Tom Hughes &lt;<i>tom (at) compton.nu</i>&gt;.</p>
<p>Code for constant()s regenerated by Nicholas Clark &lt;<i>nick (at) ccl4.org</i>&gt;.</p>
<p>Failover to different communication modes by Nick Williams &lt;<i>Nick.Williams (at) morganstanley.com</i>&gt;.</p>
<p>Extracted from core distribution for publishing on the CPAN by Sébastien Aperghis-Tramoni &lt;sebastien (at) aperghis.net&gt;.</p>
<p>XS code for using native C functions borrowed from &quot;Unix::Syslog&quot;, written by Marcus Harnisch &lt;<i>marcus.harnisch (at) gmx.net</i>&gt;.</p>
<p>Yves Orton suggested and helped for making &quot;Sys::Syslog&quot; use the native event logger under Win32 systems.</p>
<p>Jerry D. Hedden and Reini Urban provided greatly appreciated help to debug and polish &quot;Sys::Syslog&quot; under Cygwin.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-sys-syslog (at) rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=Sys-Syslog&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Sys::Syslog
</pre>
<p>You can also look for information at:</p>
<ul> <li>Perl Documentation <p>&lt;http://perldoc.perl.org/Sys/Syslog.html&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/module/Sys::Syslog&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Sys-Syslog/&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Sys-Syslog&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Sys-Syslog&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/Dist/Display.html?Queue=Sys-Syslog&gt;</p> </li>
</ul>
<p>The source code is available on Git Hub: &lt;https://github.com/maddingue/Sys-Syslog/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1990-2012 by Larry Wall and others.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

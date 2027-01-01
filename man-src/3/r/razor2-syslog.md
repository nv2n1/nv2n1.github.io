---
title: "Razor2::Syslog(3)"
name: "razor2-syslog"
section: "3"
letter: "r"
url: "/docs/linux/man/3-razor2-syslog/"
description: "Razor2::Syslog – Syslog support for Razor2"
---

<p>Razor2::Syslog -- Syslog support for Razor2</p> <h2>SYNOPSIS</h2>
<pre><code>  use Razor2::Syslog;
  my $s=new Razor2::Syslog(Facility=&gt;'local4',Priority=&gt;'debug');
  $s-&gt;send('see this in syslog',Priority=&gt;'info');</code></pre><h2>DESCRIPTION</h2>
<p>This module has been derived from Net::Syslog. Some optimizations were made to Net::Syslog, in particular support for keeping a socket open. What follows is the documentation for Net::Syslog, which completely applies to this module.</p>
<p>Net::Syslog implements the intra-host syslog forwarding protocol. It is not intended to replace the Sys::Syslog or Unix::Syslog modules, but instead to provide a method of using syslog when a local syslogd is unavailable or when you don't want to write syslog messages to the local syslog.</p>
<p>The new call sets up default values, any of which can be overridden in the send call. Keys (listed with default values) are:</p>

<pre>        Name            &lt;calling script name&gt;
        Facility        local5
        Priority        err
        SyslogPort      514
        SyslogHost      127.0.0.1
</pre>
<p>Valid Facilities are: 	kern, user, mail, daemon, auth, syslog, lpr, news, uucp, cron, 	authpriv, ftp, local0, local1, local2, local3, local4, local5, local6</p>
<p>Valid Priorities are: 	emerg, alert, crit, err, warning, notice, info, debug</p> <h2>AUTHOR</h2>
<pre> Les Howard, les@lesandchris.com
 Vipul Ved Prakash, mail@vipul.net
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b>Sys::Syslog</b>(3), <b>syslogd</b>(8), <b>Unix::Syslog</b>(3), IO::Socket, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>

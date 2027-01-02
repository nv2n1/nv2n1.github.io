---
title: "syslogd-sendtest.pl(1)"
name: "syslogd-sendtest-pl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-syslogd-sendtest-pl/"
description: "SYSLOGD-SENDTEST – Syslog Message Tests"
---

<p>SYSLOGD-SENDTEST – Syslog Message Tests</p> <h2>SYNOPSIS</h2>
<pre><code> syslod-sendtest [options] [host]</code></pre><h2>DESCRIPTION</h2>
<p>Sends sample Syslog messages.</p> <h2>OPTIONS</h2>
<pre> host           The host to send to.
                DEFAULT:  (or not specified) localhost.
 -4               Force IPv4.
 -6               Force IPv6 (overrides -4).
 -d datagram      Entire Syslog datagram.  Use double-quotes to delimit.
 --datagram       Overrides all other options except 'host'.
                  Example:
                    &quot;&lt;190&gt;Jan 01 00:00:00 host syslog.pl[123]: Message&quot;
                  DEFAULT:  (or not specified) [build from user input]
 -f facility      Syslog facility.  Valid facility:
 --facility         kernel, user, mail, system, security, internal,
                    printer, news, uucp, clock, security2, ftp, ntp,
                    audit, alert, clock2, local0, local1, local2,
                    local3, local4, local5, local6, local7
                  DEFAULT:  (or not specified) [local7]
 -h name|IP[v6]   Hostname.
 --hostname       DEFAULT:  (or not specified) localhost
 -m message       Syslog message.  Use double-quotes to delimit
 --message        if spaces are used.
                  DEFAULT:  (or not specified) [&quot;Message from ...&quot;]
 -ms              Include milliseconds in timestamp.
 --msec           Not RFC 3164 compliant.
                  DEFAULT:  (or not specified) [do not include]
 -s severity      Syslog severity.  Valid severity:
  --severity        emergency, alert, critical, error,
                    warning, notice, informational, debug
                  DEFAULT:  (or not specified) [informational]
 -y               Include year in timestamp.
 --year           Not RFC 3164 compliant.
                  DEFAULT:  (or not specified) [do not include]
</pre> <h2>LICENSE</h2>
<p>This software is released under the same terms as Perl itself. If you don't know what that means visit &lt;http://perl.com/&gt;.</p> <h2>AUTHOR</h2>
<p>Copyright (C) Michael Vincent 2010</p>
<p>&lt;http://www.VinsWorld.com&gt;</p>
<p>All rights reserved</p>

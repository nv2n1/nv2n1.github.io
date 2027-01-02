---
title: "syslogd-simple.pl(1)"
name: "syslogd-simple-pl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-syslogd-simple-pl/"
description: "SYSLOGD-SIMPLE – Simple Syslog Server"
---

<p>SYSLOGD-SIMPLE – Simple Syslog Server</p> <h2>SYNOPSIS</h2>
<pre><code> syslod-simple [options]</code></pre><h2>DESCRIPTION</h2>
<p>Listens for Syslog messages and logs to console and optional file. Tries to decode according to RFC 3164 message format. Syslog columns are:</p>

<pre>  Source IP Address
  Source UDP port
  Facility
  Severity
  Timestamp (or 0 if not matched)
  Hostname  (or 0 if not matched)
  Message
</pre> <h2>OPTIONS</h2>
<pre> -4               Force IPv4.
 -6               Force IPv6 (overrides -4).
 -d &lt;dir&gt;         Output file directory.
 --directory      DEFAULT:  (or not specified) [Current].
 -i #             UDP Port to listen on.
 --interface      DEFAULT:  (or not specified) 514.
 -l               Output list format.
 --list           DEFAULT:  (or not specified) Line.
 -t               Print time in human-readable yyyymmddhhmmss format.
 --time           DEFAULT:  (or not specified) Unix epoch.
 -w               Log to &quot;syslogd.log&quot;.
 -w -w            Log by facility in &quot;&lt;facility&gt;.log&quot;.
 -w -w -w         Log by hostname in &quot;&lt;host&gt;.log&quot;.
</pre> <h2>LICENSE</h2>
<p>This software is released under the same terms as Perl itself. If you don't know what that means visit &lt;http://perl.com/&gt;.</p> <h2>AUTHOR</h2>
<p>Copyright (C) Michael Vincent 2010</p>
<p>&lt;http://www.VinsWorld.com&gt;</p>
<p>All rights reserved</p>

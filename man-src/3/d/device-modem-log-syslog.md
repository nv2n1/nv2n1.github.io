---
title: "Device::Modem::Log::Syslog(3)"
name: "device-modem-log-syslog"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-modem-log-syslog/"
description: "Device::Modem::Log::Syslog – Syslog logging plugin for Device::Modem class"
---

<p>Device::Modem::Log::Syslog – Syslog logging plugin for Device::Modem class</p> <h2>SYNOPSIS</h2>
<pre><code>  use Device::Modem;
  my $box = Device::Modem-&gt;( log =&gt; 'syslog', ... );
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Example log class for <b>Device::Modem</b> that logs all modem activity, commands, ... to <b>syslog</b></p>
<p>It is loaded automatically at <b>Device::Modem</b> startup, only if you specify &quot;syslog&quot; value to &quot;log&quot; parameter.</p>
<p>If you don't have <b>Sys::Syslog</b> additional module installed, you will not be able to use this logging plugin, and you should better leave the default logging (to text file).</p> <h3>REQUIRES</h3>
<p>&quot;Sys::Syslog&quot;</p> <h3>EXPORTS</h3>
<p>None</p> <h2>AUTHOR</h2>
<p>Cosimo Streppone, cosimo@cpan.org</p> <h2>COPYRIGHT</h2>
<p>(C) 2002 Cosimo Streppone, cosimo@cpan.org</p>
<p>This library is free software; you can only redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>&quot;Device::Modem&quot; &quot;Device::Modem::Log::File&quot;</p>

---
title: "Device::Modem::Log::File(3)"
name: "device-modem-log-file"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-modem-log-file/"
description: "Device::Modem::Log::File – Text files logging plugin for Device::Modem class"
---

<p>Device::Modem::Log::File – Text files logging plugin for Device::Modem class</p> <h2>SYNOPSIS</h2>
<pre><code>  use Device::Modem;
  my $box = Device::Modem-&gt;new( log =&gt; 'file', ... );
  my $box = Device::Modem-&gt;new( log =&gt; 'file,name=/tmp/mymodem.log', ... );
  ...</code></pre><h2>DESCRIPTION</h2>
<p>This is meant for an example log class to be hooked to &quot;Device::Modem&quot; to provide one's favourite logging mechanism. You just have to implement your own new(), write() and close() methods.</p>
<p>Default text file is &quot;/tmp/modem.log&quot;. On Windows platforms, this goes into &quot;%TEMP%/modem.log&quot; or &quot;%TMP%/modem.log&quot;, whichever is defined. By default, if the folder of the log file does not exist, it is created.</p>
<p>This class is loaded automatically by &quot;Device::Modem&quot; class when an object is instantiated, and it is the <b>default</b> logging mechanism for &quot;Device::Modem&quot; class.</p>
<p>Normally, you should <b>not</b> need to use this class directly, because there are many other zillions of modules that do logging better than this.</p>
<p>Also, it should be pondered whether to replace &quot;Device::Modem::Log::File&quot; and mates with those better classes in a somewhat distant future.</p> <h3>REQUIRES</h3>
<p>Device::Modem</p> <h3>EXPORTS</h3>
<p>None</p> <h2>AUTHOR</h2>
<p>Cosimo Streppone, cosimo@cpan.org</p> <h2>COPYRIGHT</h2>
<p>(C) 2002 Cosimo Streppone, &lt;cosimo@cpan.org&gt;</p>
<p>This library is free software; you can only redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Device::Modem Device::Modem::Log::Syslog</p>

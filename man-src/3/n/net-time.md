---
title: "Net::Time(3)"
name: "net-time"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-time/"
description: "Net::Time – time and daytime network client interface"
---

<p>Net::Time – time and daytime network client interface</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Time qw(inet_time inet_daytime);
    print inet_time();          # use default host from Net::Config
    print inet_time('localhost');
    print inet_time('localhost', 'tcp');
    print inet_daytime();       # use default host from Net::Config
    print inet_daytime('localhost');
    print inet_daytime('localhost', 'tcp');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::Time&quot; provides subroutines that obtain the time on a remote machine.</p> <h3>Functions</h3>
<dl> 
<dt>&quot;inet_time([$host[, $protocol[, $timeout]]])&quot;</dt> 
<dd>Obtain the time on $host, or some default host if $host is not given or not defined, using the protocol as defined in RFC868. The optional argument $protocol should define the protocol to use, either &quot;tcp&quot; or &quot;udp&quot;. The result will be a time value in the same units as returned by <b>time()</b> or <i>undef</i> upon failure.</dd> 
<dt>&quot;inet_daytime([$host[, $protocol[, $timeout]]])&quot;</dt> 
<dd>Obtain the time on $host, or some default host if $host is not given or not defined, using the protocol as defined in RFC867. The optional argument $protocol should define the protocol to use, either &quot;tcp&quot; or &quot;udp&quot;. The result will be an ASCII string or <i>undef</i> upon failure.</dd>
</dl> <h2>EXPORTS</h2>
<p>The following symbols are, or can be, exported by this module:</p>
<dl> 
<dt>Default Exports</dt> 
<dd><i>None</i>.</dd> 
<dt>Optional Exports</dt> 
<dd>&quot;inet_time&quot;, &quot;inet_daytime&quot;.</dd> 
<dt>Export Tags</dt> 
<dd><i>None</i>.</dd>
</dl> <h2>KNOWN BUGS</h2>
<p><i>None</i>.</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com &lt;mailto:gbarr@pobox.com&gt;&gt;.</p>
<p>Steve Hay &lt;shay@cpan.org &lt;mailto:shay@cpan.org&gt;&gt; is now maintaining libnet as of version 1.22_02.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1995-2004 Graham Barr. All rights reserved.</p>
<p>Copyright (C) 2014, 2020 Steve Hay. All rights reserved.</p> <h2>LICENCE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself, i.e. under the terms of either the GNU General Public License or the Artistic License, as specified in the <i>LICENCE</i> file.</p> <h2>VERSION</h2>
<p>Version 3.15</p> <h2>DATE</h2>
<p>20 March 2023</p> <h2>HISTORY</h2>
<p>See the <i>Changes</i> file.</p>

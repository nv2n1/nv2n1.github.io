---
title: "Net::Domain(3)"
name: "net-domain"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-domain/"
description: "Net::Domain – Attempt to evaluate the current host's internet name and domain"
---

<p>Net::Domain – Attempt to evaluate the current host's internet name and domain</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Domain qw(hostname hostfqdn hostdomain domainname);</code></pre><h2>DESCRIPTION</h2>
<p>Using various methods <b>attempt</b> to find the Fully Qualified Domain Name (FQDN) of the current host. From this determine the host-name and the host-domain.</p>
<p>Each of the functions will return <i>undef</i> if the FQDN cannot be determined.</p> <h3>Functions</h3>
<dl> 
<dt>hostfqdn()</dt> 
<dd>Identify and return the FQDN of the current host.</dd> 
<dt>domainname()</dt> 
<dd>An alias for <b>hostfqdn()</b>.</dd> 
<dt>hostname()</dt> 
<dd>Returns the smallest part of the FQDN which can be used to identify the host.</dd> 
<dt>hostdomain()</dt> 
<dd>Returns the remainder of the FQDN after the <i>hostname</i> has been removed.</dd>
</dl> <h2>EXPORTS</h2>
<p>The following symbols are, or can be, exported by this module:</p>
<dl> 
<dt>Default Exports</dt> 
<dd><i>None</i>.</dd> 
<dt>Optional Exports</dt> 
<dd>&quot;hostname&quot;, &quot;hostdomain&quot;, &quot;hostfqdn&quot;, &quot;domainname&quot;.</dd> 
<dt>Export Tags</dt> 
<dd><i>None</i>.</dd>
</dl> <h2>KNOWN BUGS</h2>
<p>See &lt;https://rt.cpan.org/Dist/Display.html?Status=Active&amp;Queue=libnet&gt;.</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com &lt;mailto:gbarr@pobox.com&gt;&gt;.</p>
<p>Adapted from Sys::Hostname by David Sundstrom &lt;sunds@asictest.sc.ti.com &lt;mailto:sunds@asictest.sc.ti.com&gt;&gt;.</p>
<p>Steve Hay &lt;shay@cpan.org &lt;mailto:shay@cpan.org&gt;&gt; is now maintaining libnet as of version 1.22_02.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1995-1998 Graham Barr. All rights reserved.</p>
<p>Copyright (C) 2013-2014, 2020 Steve Hay. All rights reserved.</p> <h2>LICENCE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself, i.e. under the terms of either the GNU General Public License or the Artistic License, as specified in the <i>LICENCE</i> file.</p> <h2>VERSION</h2>
<p>Version 3.15</p> <h2>DATE</h2>
<p>20 March 2023</p> <h2>HISTORY</h2>
<p>See the <i>Changes</i> file.</p>

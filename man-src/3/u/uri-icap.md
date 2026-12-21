---
title: "URI::icap(3)"
name: "uri-icap"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-icap/"
description: "URI::icap – URI scheme for ICAP Identifiers"
---

<p>URI::icap – URI scheme for ICAP Identifiers</p> <h2>VERSION</h2>
<p>Version 5.20</p> <h2>SYNOPSIS</h2>
<pre><code>    use URI::icap;
    my $uri = URI-&gt;new('icap://icap-proxy.example.com/');</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the &quot;icap:&quot; URI scheme defined in RFC 3507 &lt;http://tools.ietf.org/html/rfc3507&gt;, for the Internet Content Adaptation Protocol &lt;https://en.wikipedia.org/wiki/Internet_Content_Adaptation_Protocol&gt;.</p> <h2>SUBROUTINES/METHODS</h2>
<p>This module inherits the behaviour of URI::http and overrides the default_portdefault_port&gt; method.</p> <h3>default_port</h3>
<p>The default port for icap servers is 1344</p> <h2>DIAGNOSTICS</h2>
<p>See URI</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>See URI and URI</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported</p> <h2>BUGS AND LIMITATIONS</h2>
<p>See URI</p> <h2>SEE ALSO</h2>
<p>RFC 3507 &lt;http://tools.ietf.org/html/rfc3507&gt;</p> <h2>AUTHOR</h2>
<p>David Dick, &quot;&lt;ddick at cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2016 David Dick.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>

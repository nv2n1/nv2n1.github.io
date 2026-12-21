---
title: "URI::icaps(3)"
name: "uri-icaps"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-icaps/"
description: "URI::icaps – URI scheme for ICAPS Identifiers"
---

<p>URI::icaps – URI scheme for ICAPS Identifiers</p> <h2>VERSION</h2>
<p>Version 5.20</p> <h2>SYNOPSIS</h2>
<pre><code>    use URI::icaps;
    my $uri = URI-&gt;new('icaps://icap-proxy.example.com/');</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the &quot;icaps:&quot; URI scheme defined in RFC 3507 &lt;http://tools.ietf.org/html/rfc3507&gt;, for the Internet Content Adaptation Protocol &lt;https://en.wikipedia.org/wiki/Internet_Content_Adaptation_Protocol&gt;.</p> <h2>SUBROUTINES/METHODS</h2>
<p>This module inherits the behaviour of URI::icap and overrides the securesecure&gt; method.</p> <h3>secure</h3>
<p>returns 1 as icaps is a secure protocol</p> <h2>DIAGNOSTICS</h2>
<p>See URI::icap</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>See URI::icap</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported</p> <h2>BUGS AND LIMITATIONS</h2>
<p>See URI::icap</p> <h2>SEE ALSO</h2>
<p>RFC 3507 &lt;http://tools.ietf.org/html/rfc3507&gt;</p> <h2>AUTHOR</h2>
<p>David Dick, &quot;&lt;ddick at cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2016 David Dick.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>

---
title: "URI::smb(3)"
name: "uri-smb"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-smb/"
description: "URI::smb – Samba/CIFS URI scheme"
---

<p>URI::smb – Samba/CIFS URI scheme</p> <h2>SYNOPSIS</h2>
<pre><code>    my $uri = URI-&gt;new('smb://authdomain;user:password@server/share/path');</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the (unofficial) &quot;smb:&quot; URI scheme described in &lt;http://www.ubiqx.org/cifs/Appendix-D.html&gt;.</p> <h2>SUBROUTINES/METHODS</h2> <h3>default_port</h3>
<p>The default port for accessing Samba/Windows File Servers is 445</p> <h3>user</h3>
<p>Get or set the user part of the URI (without the authdomain)</p> <h3>authdomain</h3>
<p>Get or set the authentication authdomain part of the URI. This value is only available if the user is already set.</p> <h3>sharename</h3>
<p>Helper method to get the share name from path</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>BUGS AND LIMITATIONS</h2>
<p>See URI</p> <h2>SEE ALSO</h2>
<p>&lt;http://www.ubiqx.org/cifs/Appendix-D.html&gt;</p> <h2>AUTHOR</h2>
<p>I. M. Bur &lt;github@lty.cz&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>

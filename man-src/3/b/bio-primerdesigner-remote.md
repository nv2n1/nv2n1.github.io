---
title: "Bio::PrimerDesigner::Remote(3)"
name: "bio-primerdesigner-remote"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-primerdesigner-remote/"
description: "Bio::PrimerDesigner::Remote – A class for remote access to Bio::PrimerDesigner"
---

<p>Bio::PrimerDesigner::Remote – A class for remote access to Bio::PrimerDesigner</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::PrimerDesigner::Remote;</code></pre><h2>DESCRIPTION</h2>
<p>Interface to the server-side binaries. Passes the primer design parameters to a remote CGI, which uses a server-side installation of Bio::PrimerDesigner to process the request.</p> <h2>METHODS</h2> <h3>CGI_request</h3>
<p>Passes arguments to the URL of the remote Bio::PrimerDesigner CGI and returns the raw output for further processing by local design classes.</p> <h3>check</h3>
<p>Tests the URL to make sure the host is live and the CGI returns the expected results.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2003-2009 Sheldon McKay &lt;mckays@cshl.edu&gt;, Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 3 or any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>SEE ALSO</h2>
<p>Bio::PrimerDesigner, primer_designer.cgi.</p>

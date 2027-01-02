---
title: "debget(1)"
name: "debget"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debget/"
description: "debget – Fetch one or more .deb files for a package in APT's database"
---

<p>debget – Fetch one or more .deb files for a package in APT's database</p> <h2>SYNOPSIS</h2>
<pre><code>debget package[=version] [package&gt;[=version] ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>debget</b> fetches <i>.deb</i> files for one or more packages from an Debian mirror. It uses <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8)'s <i>download</i> subcommand to download the package so it will download the same version from the same server as <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8)'s <i>install</i> subcommand would do. The <i>.deb</i> file will be saved into your current working directory.</p>
<p>If a &quot;=<i>version</i>&quot; with a package version number is appended to a package name, that package version (if available) will be downloaded.</p> <h2>AUTHOR</h2>
<p>Matt Zimmerman &lt;mdz@debian.org&gt;, Axel Beckert &lt;abe@debian.org&gt;</p>
<p>This manpage was written by Frank Lichtenheld &lt;frank@lichtenheld.de&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2001 Matt Zimmerman &lt;mdz@debian.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>On Debian systems, a copy of the GNU General Public License version 2 can be found in <i>/usr/share/common-licenses/GPL-2</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8)</p>

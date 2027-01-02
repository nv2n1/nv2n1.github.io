---
title: "idl2deb(1)"
name: "idl2deb"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idl2deb/"
description: "idl2deb – Create a Debian package for CORBA monitoring from IDL"
---

<p>idl2deb – Create a Debian package for CORBA monitoring from IDL</p> <h2>SYNOPSIS</h2>
<pre><code>idl2deb [ -d &lt;opts&gt; ] [ --dbopts=&lt;opts&gt; ] [ -e &lt;address&gt; ] [ --email=&lt;address&gt; ] [ -h ] [ --help ] [ -i &lt;idlfile&gt; ] [ --idl=&lt;idlfile&gt; ] [ -n &lt;name&gt; ] [ --name=&lt;name&gt; ] [ -p ] [ --preserve ] [ -v ] [ --version ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>idl2deb</b> command. <b>idl2deb</b> takes an CORBA IDL file as input and creates a Debian package from it. The package contains a loadable module for the Wireshark network analyzer.</p> <h2>OPTIONS</h2>
<p>-d &lt;opts&gt; --dbopts=&lt;opts&gt;</p>
<p>options for dpkg-buildpackage.</p>
<p>-e &lt;address&gt; --email=&lt;address&gt;</p>
<p>use e-mail address.</p>
<p>-h --help</p>
<p>print help and exit.</p>
<p>-i &lt;idlfile&gt; --idl=&lt;idlfile&gt;</p>
<p>IDL file to use (mandatory)</p>
<p>-n &lt;name&gt; --name=&lt;name&gt;</p>
<p>use user name.</p>
<p>-p --preserve</p>
<p>do not overwrite files.</p>
<p>-v --version</p>
<p>print version and exit.</p> <h2>EXAMPLES</h2>
<p>/usr/bin/idl2deb -e <i></i> &lt;me@foo.net&gt; -i bar.idl \-n &quot;My Name&quot; -d &quot;-rfakeroot -uc -us&quot;-d &quot;-rfakeroot -uc -us&quot;</p> <h2>SEE ALSO</h2>
<p>A lot of tools are used, which you have to <b>apt-get install</b>: wireshark-dev, python, cdbs, autotools-dev, debhelper, dpkg-dev.</p> <h2>COPYING</h2>
<p>This manual page was written by W. Borgert <i></i> &lt;debacle@debian.org&gt; for Debian GNU/Linux (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p> <h2>AUTHOR</h2>
<p><b>W. Borgert</b> Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003, 2005 W. Borger</p>

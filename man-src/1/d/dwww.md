---
title: "dwww(1)"
name: "dwww"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dwww/"
description: "dwww – access documentation via WWW"
---

<p>dwww – access documentation via WWW</p> <h2>SYNOPSIS</h2>
<pre><code>http://localhost/dwww/index.html
dwww
dwww program-name | package-name</code></pre><h2>DESCRIPTION</h2>
<p>A typical Linux system has documentation in many formats (manual pages, info files, READMEs, and so on). dwww makes it possible to access all of these via the same interface, a WWW browser. This makes it easier to use the documentation.</p>
<p>To use dwww, load the URL given in the SYNOPSIS. If you have a web browser installed, you can also just run the dwww command which loads the URL. If BROWSER environment variable is set, <b>dwww</b> uses <b><a href="/docs/linux/man/1-sensible-browser/">sensible-browser</a></b>(1) to load the URL. Otherwise, <b>dwww</b> first tries to use browser specified by DWWW_BROWSER or DWWW_X11_BROWSER configuration variable (cf. <b>dwww</b>(7)), than will use <b><a href="/docs/linux/man/1-sensible-browser/">sensible-browser</a></b>(1) command.</p>
<p>If optional argument <i>program-name</i> or <i>package-name</i> is specified, <b>dwww</b> will search all documentation related to given program or package.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>BROWSER</dt> 
<dd>Program used to load the above mentioned URL.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/dwww/dwww.conf</i></dt> 
<dd>Configuration file for dwww.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dwww-find</b>(8), <b>dwww</b>(7), <b><a href="/docs/linux/man/1-sensible-browser/">sensible-browser</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius &lt;liw@iki.fi&gt;. Modified by Robert Luberda &lt;robert@debian.org&gt;. <br/> Bugs should be reported via the Debian Bug Tracking System at &lt;URL:https://bugs.debian.org/&gt;.</p>
<p>dwww is licensed via the GNU General Public License. While it has been written for Debian, porting it to other systems is strongly encouraged.</p>

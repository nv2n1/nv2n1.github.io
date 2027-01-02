---
title: "dman(1)"
name: "dman"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dman/"
description: "dman – read man pages from manpages.debian.org"
---

<p>dman – read man pages from manpages.debian.org</p> <h2>SYNOPSIS</h2>
<pre><code>dman [ --release suite ] man-page</code></pre><h2>DESCRIPTION</h2>
<p><b>dman</b> fetches a manpage from the online service manpages.debian.org using and curl and displays it locally using man -l. If the <b>--release</b> argument is provided, packages are fetched from that suite instead of the default suite, found through /etc/lsb-release or lsb_release -c -s.</p> <h2>ENVIRONMENT</h2>
<p><b>dman</b> will fetch translated pages first if the $<b>LANG</b> or $<b>LC_MESSAGES</b> environment variables are set. It will fallback to the default manpage if the translated version is not found.</p> <h2>AUTHOR</h2>
<p><b>dman</b> was written by Dustin Kirkland &lt;kirkland@ubuntu.com&gt;, based on a framework by Kees Cook &lt;kees@ubuntu.com&gt; and ported to the <b>debiman</b> framework by Antoine Beaupré &lt;anarcat@debian.org&gt;. Axel Beckert and Javier Fernández-Sanguino have also contributed to this program.</p>
<p>This manpage was written by Antoine Beaupré.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-man/">man</a></b>(1) <b>debiman</b>(1)</p>

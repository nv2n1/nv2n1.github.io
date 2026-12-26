---
title: "deb-conffiles(5)"
name: "deb-conffiles"
section: "5"
letter: "d"
url: "/docs/linux/man/5-deb-conffiles/"
description: "deb-conffiles – package conffiles"
---

<p>deb-conffiles – package conffiles</p> <h2>SYNOPSIS</h2>
<pre><code>DEBIAN/conffiles</code></pre><h2>DESCRIPTION</h2>
<p>A package declares its list of conffiles by including a <i>conffiles</i> file in its control archive (i.e. <i>DEBIAN/conffiles</i> during package creation).</p>
<p>This file contains a list of files, one per line, with an optional leading flag separated by whitespace. The conffiles must be listed as absolute pathnames. Trailing whitespace will be trimmed, but empty or whitespace-only lines are not accepted.</p>
<p>Files without a flag should exist in the binary package, otherwise <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1) will ignore them.</p>
<p>There is currently only one flag supported, <b>remove-on-upgrade</b>, to mark that a conffile needs to be removed on the next upgrade (since dpkg 1.20.6). These files must not exist in the binary package, as both <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1) and <b><a href="/docs/linux/man/1-dpkg-deb/">dpkg-deb</a></b>(1) will not accept building nor processing such binary packages.</p> <h2>EXAMPLE</h2>
<pre> /etc/alternatives/README
 /etc/cron.daily/dpkg
 /etc/dpkg/dpkg.cfg
 /etc/logrotate.d/dpkg
 remove-on-upgrade /etc/some-old-file.conf
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg-deb/">dpkg-deb</a></b>(1), <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1).</p>

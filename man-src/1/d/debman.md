---
title: "debman(1)"
name: "debman"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debman/"
description: "debman – read man pages from uninstalled packages"
---

<p>debman – read man pages from uninstalled packages</p> <h2>SYNOPSIS</h2>
<pre><code>debman -f filename [-- man(1) options] name
debman -p package [-- man(1) options] name
debman -p package=version [-- man(1) options] name</code></pre><h2>DESCRIPTION</h2>
<p><b>debman</b> extracts a Debian package into a temporary directory and displays manual pages from it. If the <b>-f</b> option is used, it will use a local <i>.deb</i> file; if the <b>-p</b> option is used, it will download the named package using <b>debget</b>. If a version number is appended with &quot;=&quot; to the package name, the package of that version will be used (if known to APT).</p> <h2>ENVIRONMENT</h2>
<p><b>debman</b> intentionally ignores any $<b>MANPATH</b> environment variable that might be set, and constructs its own such that only manual pages within the package will be displayed.</p> <h2>AUTHOR</h2>
<p><b>debman</b> was written by Colin Watson &lt;cjwatson@debian.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b>debget</b>(1)</p>

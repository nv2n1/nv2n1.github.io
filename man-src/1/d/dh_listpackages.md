---

title: "dh_listpackages(1)"
name: "dh_listpackages"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_listpackages/"
description: "dh_listpackages – list binary packages debhelper will act on"
---

<p>dh_listpackages – list binary packages debhelper will act on</p> <h2>SYNOPSIS</h2>
<pre><code>dh_listpackages [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_listpackages</b> is a debhelper program that outputs a list of all binary packages debhelper commands will act on. If you pass it some options, it will change the list to match the packages other debhelper commands would act on if passed the same options.</p>
<p>Packages are listed in the order they appear in <i>debian/control</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>

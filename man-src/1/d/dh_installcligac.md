---
title: "dh_installcligac(1)"
name: "dh_installcligac"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installcligac/"
description: "dh_installcligac – register assemblies to be late installed into a GAC"
---

<p>dh_installcligac – register assemblies to be late installed into a GAC</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installcligac [debhelper options] [-n]</code></pre><h2>DESCRIPTION</h2>
<p>dh_installcligac is a debhelper program that is responsible for installing assemblies and related files used by the Debian cli-common package into GAC of all installed runtimes.</p>
<p>It also automatically generates the postinst and prerm commands needed to late install the assemblies. See <b><a href="/docs/linux/man/1-dh_installdeb/">dh_installdeb</a></b>(1) for an explanation of how this works.</p>
<p>This is based on <b><a href="/docs/linux/man/1-dh_installemacsen/">dh_installemacsen</a></b>(1) in the emacsen-common package.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--noscripts</b></dt> 
<dd>Do not modify postinst/prerm scripts.</dd>
</dl> <h2>NOTES</h2>
<p>Note that this command is not idempotent. &quot;dh_prep&quot; should be called between invocations of this command. Otherwise, it may cause multiple instances of the same text to be added to maintainer scripts.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of cli-common-dev.</p> <h2>AUTHOR</h2>
<p>Dylan R. E. Moonfire &lt;debian@mfgames.com&gt;</p>

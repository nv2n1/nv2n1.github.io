---

title: "dh_lintian(1)"
name: "dh_lintian"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_lintian/"
description: "dh_lintian – install lintian override files into package build directories"
---

<p>dh_lintian – install lintian override files into package build directories</p> <h2>SYNOPSIS</h2>
<pre><code>dh_lintian [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_lintian</b> is a debhelper program that is responsible for installing override files used by lintian into package build directories.</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.lintian-overrides</dt> 
<dd>Installed into usr/share/lintian/overrides/<i>package</i> in the package build directory. This file is used to suppress erroneous lintian diagnostics.</dd> 
<dt><i>debian/source/lintian-overrides</i></dt> 
<dd>These files are not installed, but will be scanned by lintian to provide overrides for the source package.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>debhelper</b>(1)</p>
<p>This program is a part of debhelper.</p>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Steve Robbins &lt;smr@debian.org&gt;</p>

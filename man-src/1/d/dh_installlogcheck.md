---

title: "dh_installlogcheck(1)"
name: "dh_installlogcheck"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installlogcheck/"
description: "dh_installlogcheck – install logcheck rulefiles into etc/logcheck/"
---

<p>dh_installlogcheck – install logcheck rulefiles into etc/logcheck/</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installlogcheck [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installlogcheck</b> is a debhelper program that is responsible for installing logcheck rule files.</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.logcheck.cracking</dt> 
 
<dt>debian/<i>package</i>.logcheck.violations</dt> 
 
<dt>debian/<i>package</i>.logcheck.violations.ignore</dt> 
 
<dt>debian/<i>package</i>.logcheck.ignore.workstation</dt> 
 
<dt>debian/<i>package</i>.logcheck.ignore.server</dt> 
 
<dt>debian/<i>package</i>.logcheck.ignore.paranoid</dt> 
<dd>Each of these files, if present, are installed into corresponding subdirectories of <i>etc/logcheck/</i> in package build directories.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name=</b><i>name</i></dt> 
<dd>Look for files named <i>debian/package.name.logcheck.*</i> and install them into the corresponding subdirectories of <i>etc/logcheck/</i>, but use the specified name instead of that of the package.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Jon Middleton &lt;jjm@debian.org&gt;</p>

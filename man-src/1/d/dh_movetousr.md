---
title: "dh_movetousr(1)"
name: "dh_movetousr"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_movetousr/"
description: "dh_movetousr – canonicalize location according to merged-/usr"
---

<p>dh_movetousr – canonicalize location according to merged-/usr</p> <h2>SYNOPSIS</h2>
<pre><code>dh_movetousr [debhelper options] [--fail-noop | --warn-noop]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_movetousr</b> is a <b>debhelper</b> program that canonicalizes paths inside packages according to merged-/usr. Shipping aliased paths is known to cause problems with <b>dpkg</b>, so this helper moves all affected files to <i>/usr</i> regardless of how they were installed. The compatibility symlinks ensure that converted packages continue to work. In the process, absolute symbolic links may become relative or vice versa due to Debian policy section 10.5.</p>
<p>Please keep in mind that moving files in this way is known to cause problems. Known problems have been documented at &lt;https://people.debian.org/~helmutg/dep17.html&gt;. For instance, if files have been moved between packages, use of this tool may cause file loss during upgrades (P1). Most problems can be detected by &lt;https://salsa.debian.org/helmutg/dumat&gt;, which uses the Debian bug tracking for feedback. Therefore, it is recommended to upload to <b>experimental</b> when moving files (e.g. using this helper) or restructuring packages that earlier moved files. A particular problem not being detected is about <b>dpkg-statoverride</b> (P5). Please review uses of <b>dpkg-statoverride</b> in maintainer scripts and update them as needed. For these reasons, <b>dh_movetousr</b> is not automatically enabled in e.g. a compatibility level.</p>
<p>While we want to move files to <i>/usr</i> in <b>trixie</b> and beyond, we do not want to move them in <b>bookworm</b> and earlier. This poses challenges to backporting packages, because any such moves have to be reverted during the backport. A backport of <b>debhelper</b> to <b>bookworm</b> shall include a stub for this helper doing nothing to achieve this goal. For packages that do not need to be backported (e.g. packages targeting <b>forky</b> and beyond), consider updating locations instead of using this helper. When the only affected type of file is <b>systemd</b> units, consider using <b>dh_installsystemd</b> or detecting the unit location from &quot;pkgconf --variable=systemdsystemunitdir systemd&quot; instead of this helper as both will work in backports.</p>
<p>For further information on the state of the transition refer to &lt;https://wiki.debian.org/UsrMerge&gt;.</p>
<p><b>dh_movetousr</b> shall be removed from <b>debhelper</b> during <b>forky+1</b> is release cycle.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--fail-noop</b></dt> 
<dd>Fail if no files were found in aliased locations and therefore no change has been performed.</dd> 
<dt><b>--warn-noop</b></dt> 
<dd>Warn if no files were found in aliased locations and therefore no change has been performed.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>  Build-Depends: dh-sequence-movetousr
</pre>
<p>Enable this tool in a package that uses <b>dh</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Helmut Grohne &lt;helmut@subdivi.de&gt;</p>

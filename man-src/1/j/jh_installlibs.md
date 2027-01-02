---
title: "jh_installlibs(1)"
name: "jh_installlibs"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jh_installlibs/"
description: "jh_installlibs – installs jar files in usr/share/java of a package"
---

<p>jh_installlibs – installs jar files in usr/share/java of a package</p> <h2>SYNOPSIS</h2>
<p>jh_installlibs [debhelper options]</p><p>jh_installlibs [debhelper options] [-ppackage] [--classpath=cp] [jar [...]]</p><h2>DESCRIPTION</h2>
<p>For library packages Debian Java policy currently requires that the libraries be installed to /usr/share/java in a versioned format and with an unversioned symlink. <b>jh_installlibs</b> will take a jar and correctly install it.</p>
<p>As with debhelper programs, this can either take a jar as a parameter, or read a list of jars from a file in the Debian directory. It also follows the -p, -i and -a semantics of debhelper for selecting which packages to install the jar to. When operating on a package, <b>jh_installlibs</b> will read the list of library jars from <i>debian/package.jlibs</i> or <i>debian/jlibs</i>.</p>
<p>The <i>jlibs</i> file is a list of jars to install, one per line, and works exactly the same as listing them on the command line. Each jar is installed to debian/<i>package</i>/usr/share/java/ in the appropriate versioned and unversioned forms.</p>
<p>If the jars built by upstream already contain the version number, this will be stripped before installing. <b>jh_installlibs</b> will also try to strip the upstream version number of any ds or dfsg suffix. Other version-mangling options or explicit version numbers can also be provided.</p> <h2>FILES</h2>
<dl> 
<dt><i>debian/package.jlibs</i>, <i>debian/jlibs</i></dt> 
<dd>The <i>jlibs</i> file is a list of jars to install, one per line, and works exactly the same as listing them on the command line. Each jar is installed to debian/<i>package</i>/usr/share/java/ in the appropriate versioned and unversioned forms. <p>Note that unlike most other debhelper commands, <b>jh_installlibs</b> will use <i>debian/jlibs</i> as a fallback configuration file for <i>all</i> packages that it acts on. Other debhelper commands usually only apply this fallback to the &quot;main package&quot;.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-mangle</b></dt> 
<dd>Do not try to sanitize the upstream version number.</dd> 
<dt><b>--upstream-version=</b><i>version</i></dt> 
<dd>Use <i>version</i> as the upstream version. This option implies <b>--no-mangle</b></dd> 
<dt><b>--version-strip=</b><i>regex</i></dt> 
<dd>Use <i>regex</i> instead of the built-in rules for sanitizing the upstream version number. <p>This option is ignored when <b>--no-mangle</b> is passed (or implied by another option).</p> </dd>
</dl>
<p>Beyond the above, <b>jh_classpath</b> also accepts the shared debhelper options documented in <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of javahelper and uses debhelper as backend. There are also tutorials in /usr/share/doc/javahelper.</p> <h2>AUTHOR</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p>

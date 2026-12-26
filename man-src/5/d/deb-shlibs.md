---
title: "deb-shlibs(5)"
name: "deb-shlibs"
section: "5"
letter: "d"
url: "/docs/linux/man/5-deb-shlibs/"
description: "deb-shlibs – Debian shared library information file"
---

<p>deb-shlibs – Debian shared library information file</p> <h2>SYNOPSIS</h2>
<pre><code>debian/shlibs, debian/binary-name.shlibs, DEBIAN/shlibs</code></pre><h2>DESCRIPTION</h2>
<p><b>shlibs</b> files map shared library names and versions (<i>SONAMEs</i>) to dependencies suitable for a package control file. There is one entry per line. Blank lines are <b>not</b> allowed. Lines beginning with a <b>#</b> character are considered commentary, and are ignored. All other lines must have the format:</p>

<p>[<i>type</i><b>:</b>] <i>library</i> <i>version</i> <i>dependencies</i></p>
<p>The <i>library</i> and <i>version</i> fields are whitespace-delimited, but the <i>dependencies</i> field extends to the end of the line. The <i>type</i> field is optional and normally not needed.</p>
<p>The <i>dependencies</i> field has the same syntax as the <b>Depends</b> field in a binary control file, see <b><a href="/docs/linux/man/5-deb-control/">deb-control</a></b>(5).</p> <h2>SONAME FORMATS</h2>
<p>The SONAME formats supported are:</p>

<p><i>name</i>.so.<i>version</i></p>
<p>and</p>

<p><i>name</i>-<i>version</i>.so</p>
<p>where <i>name</i> is usually prefixed by <b>lib</b>.</p>
<p>The former tends to be used by shared libraries with stable interfaces. The latter by shared libraries with unstable interfaces, where the whole version becomes part of the SONAME and needs to be specified in full when linking against those libraries.</p> <h2>EXAMPLES</h2>
<p>The <b>shlibs</b> file for a typical library package, named <i>libcrunch1</i>, that provides one library whose SONAME is <i>libcrunch.so.1</i>, might read</p>

<pre> libcrunch 1 libcrunch1 (&gt;= 1.2-1)
</pre>
<p>The <i>dependencies</i> must mention the most recent version of the package that added new symbols to the library: in the above example, new symbols were added to version 1.2 of <i>libcrunch</i>. This is not the only reason the dependencies might need to be tightened.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-deb-control/">deb-control</a></b>(5), <b><a href="/docs/linux/man/5-deb-symbols/">deb-symbols</a></b>(5), <b><a href="/docs/linux/man/1-dpkg-shlibdeps/">dpkg-shlibdeps</a></b>(1).</p>

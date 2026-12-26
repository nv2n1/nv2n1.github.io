---

title: "dh_missing(1)"
name: "dh_missing"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_missing/"
description: "dh_missing – check for missing files"
---

<p>dh_missing – check for missing files</p> <h2>SYNOPSIS</h2>
<pre><code>dh_missing [-Xitem] [--sourcedir=dir] [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_missing</b> compares the list of installed files with the files in the source directory. If any of the files (and symlinks) in the source directory were not installed to somewhere, it will warn on stderr about that (<b>--list-missing</b>) or fail (<b>--fail-missing</b>).</p>
<p>Please note that in compat 11 and earlier without either of these options, <b>dh_missing</b> will silently do nothing. In compat 12, <b>--list-missing</b> is the default In compat 13 and later, <b>--fail-missing</b> is the default.</p>
<p>This may be useful if you have a large package and want to make sure that you don't miss installing newly added files in new upstream releases.</p>
<p>Remember to test different kinds of builds (dpkg-buildpackage -A/-B/...) as you may experience varying results when only a subset of the packages are built.</p> <h2>FILES</h2>
<dl> 
<dt>debian/not-installed</dt> 
<dd>List the files that are deliberately not installed in <i>any</i> binary package. Paths listed in this file are ignored by <b>dh_missing</b>. However, it is <b>not</b> a method to exclude files from being installed by any of the debhelper tool. If you want a tool to not install a given file, please use its <b>--exclude</b> option (where available). <p><b>dh_missing</b> will expand wildcards in this file (since debhelper 11.1). Wildcards without matches will be ignored.</p> <p>Supports substitution variables in compat 13 and later as documented in <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7).</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--list-missing</b></dt> 
<dd>Warn on stderr about source files not installed to somewhere. <p>Note that many dh-tools acting on a path will mark the path as installed even if it has been excluded via <b>-X</b> or <b>--exclude</b>. This is also seen when a dh-tool is acting on a directory and exclusion is used to ignore some files in the directory. In either case, this will make <b>dh_missing</b> silently assume the excluded files have been handled.</p> <p>This is the default in compat 12.</p> </dd> 
<dt><b>--fail-missing</b></dt> 
<dd>This option is like <b>--list-missing</b>, except if a file was missed, it will not only list the missing files, but also fail with a nonzero exit code. <p>This is the default in compat 13 and later.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Michael Stapelberg &lt;stapelberg@debian.org&gt;</p>

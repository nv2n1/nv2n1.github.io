---

title: "dh_installchangelogs(1)"
name: "dh_installchangelogs"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installchangelogs/"
description: "dh_installchangelogs – install changelogs into package build directories"
---

<p>dh_installchangelogs – install changelogs into package build directories</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installchangelogs [debhelper options] [-k] [-Xitem] [--no-trim] [upstream]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installchangelogs</b> is a debhelper program that is responsible for installing changelogs into package build directories.</p>
<p>An upstream <i>changelog</i> file may be specified as an option. If none is specified, <b>dh_installchangelogs</b> may look for files with names that seem likely to be changelogs as described in the next paragraphs.</p>
<p>If a changelog file is specified and is an <i>html</i> file (determined by file extension), it will be installed as <i>usr/share/doc/package/changelog.html</i> instead. If the html changelog is converted to plain text, that variant can be specified as a second parameter. When no plain text variant is specified, a short <i>usr/share/doc/package/changelog</i> is generated, pointing readers at the html changelog file.</p>
<p>The <b>debchange</b>-style Debian changelogs are trimmed to include only entries more recent than the release date of <i>oldstable</i>. No trimming will be performed if the <b>--no-trim</b> option is passed or if the <b>DEB_BUILD_OPTIONS</b> environment variable contains <b>notrimdch</b>.</p> <h2>FILES</h2>
<dl> 
<dt><i>debian/changelog</i></dt> 
 
<dt><i>debian/NEWS</i></dt> 
 
<dt>debian/<i>package</i>.changelog</dt> 
 
<dt>debian/<i>package</i>.NEWS</dt> 
<dd>Automatically installed into usr/share/doc/<i>package</i>/ in the package build directory. <p>Use the package specific name if <i>package</i> needs a different <i>NEWS</i> or <i>changelog</i> file.</p> <p>The <i>changelog</i> file is installed with a name of changelog for native packages, and <i>changelog.Debian</i> for non-native packages. The <i>NEWS</i> file is always installed with a name of <i>NEWS.Debian</i>.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>Keep the original name of the upstream changelog. This will be accomplished by installing the upstream changelog as <i>changelog</i>, and making a symlink from that to the original name of the <i>changelog</i> file. This can be useful if the upstream changelog has an unusual name, or if other documentation in the package refers to the <i>changelog</i> file.</dd> 
<dt><b>-X</b><i>item</i>, <b>--exclude=</b><i>item</i></dt> 
<dd>Exclude upstream <i>changelog</i> files that contain <i>item</i> anywhere in their filename from being installed. <p>Note that directory name of the changelog is also part of the match.</p> </dd> 
<dt><b>--no-trim</b></dt> 
<dd>Install the full changelog, not its trimmed version that includes only recent entries.</dd> 
<dt><i>upstream</i></dt> 
<dd>Install this file as the upstream changelog.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>

---

title: "dh_installcatalogs(1)"
name: "dh_installcatalogs"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installcatalogs/"
description: "dh_installcatalogs – install and register SGML Catalogs"
---

<p>dh_installcatalogs – install and register SGML Catalogs</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installcatalogs [debhelper options] [-n]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installcatalogs</b> is a debhelper program that installs and registers SGML catalogs. It complies with the Debian XML/SGML policy.</p>
<p>Catalogs will be registered in a supercatalog, in <i>/etc/sgml/package.cat</i>.</p>
<p>This command automatically adds maintainer script snippets for registering and unregistering the catalogs and supercatalogs (unless <b>-n</b> is used). These snippets are inserted into the maintainer scripts and the <b>triggers</b> file by <b>dh_installdeb</b>; see <b><a href="/docs/linux/man/1-dh_installdeb/">dh_installdeb</a></b>(1) for an explanation of Debhelper maintainer script snippets.</p>
<p>A dependency on <b>sgml-base</b> will be added to <b>${misc:Depends}</b>, so be sure your package uses that variable in <i>debian/control</i>.</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.sgmlcatalogs</dt> 
<dd>Lists the catalogs to be installed per package. Each line in that file should be of the form &quot;<i>source</i> <i>dest</i>&quot;, where <i>source</i> indicates where the catalog resides in the source tree, and <i>dest</i> indicates the destination location for the catalog under the package build area. <i>dest</i> should start with <i>/usr/share/sgml/</i>. <p>Supports substitution variables in compat 13 and later as documented in <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7).</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--no-scripts</b></dt> 
<dd>Do not modify <i>postinst</i>/<i>postrm</i>/<i>prerm</i> scripts nor add an activation trigger.</dd>
</dl> <h2>NOTES</h2>
<p>Note that this command is not idempotent. <b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1) should be called between invocations of this command. Otherwise, it may cause multiple instances of the same text to be added to maintainer scripts.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p><i>/usr/share/doc/sgml-base-doc/</i></p> <h2>AUTHOR</h2>
<p>Adam Di Carlo &lt;aph@debian.org&gt;</p>

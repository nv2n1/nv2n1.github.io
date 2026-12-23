---

title: "dh_installxmlcatalogs(1)"
name: "dh_installxmlcatalogs"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installxmlcatalogs/"
description: "dh_installxmlcatalogs – install and register XML catalog files"
---

<p>dh_installxmlcatalogs – install and register XML catalog files</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installxmlcatalogs [debhelper options]
    [-n]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installxmlcatalogs</b> is a debhelper program that installs and registers XML catalog files. It complies with the Debian XML/SGML policy.</p>
<p>The file <i>debian/</i><i>package</i><i>.xmlcatalogs</i> lists the local XML catalog files to be installed per package as well as the XML entities in those local XML catalog files that are to be registered in the XML catalog system.</p>
<p>The local XML catalog file entries in that file should be of the form &quot;local;source;dest&quot;, where the verbatim &quot;local&quot; indicates this is an entry for a local XML catalog file, &quot;source&quot; indicates where the local XML catalog resides in the source tree, and &quot;dest&quot; indicates the destination location for the local XML catalog under the package build area. &quot;dest&quot; should start with <i>/usr/share/xml/</i>.</p>
<p>The entries for the XML entities to be registered in the package XML catalog file should be of the form &quot;package;type;id;catalog&quot;, where the verbatim &quot;package&quot; indicates this is an entry for an XML entity to be registered in the package XML catalog file, &quot;type&quot; indicates the XML entity type (public, system, uri), &quot;id&quot; indicates the XML entity id, and &quot;catalog&quot; indicates the local XML catalog file.</p>
<p>The entries for the XML entities to be registered in the root XML catalog file should be of the form &quot;root;type;id&quot;, where the verbatim &quot;root&quot; indicates this is an entry for an XML entity to be registered in the root XML catalog file, &quot;type&quot; indicates the XML entity type (public, system, uri), and &quot;id&quot; indicates the XML entity id.</p>
<p>If an entry for is to be registered identically in the root catalog and the package catalog file, you can use the form &quot;root-and-package;type;id;catalog&quot;, where the verbatim &quot;root-and-package&quot; indicates this is an entry for an XML entity to be registered in both the root and package XML catalog files, &quot;type&quot; indicates the XML entity type (public, system, uri), &quot;id&quot; indicates the XML entity id, and &quot;catalog&quot; indicates the local XML catalog file.</p>
<p>XML entity types are described in <b><a href="/docs/linux/man/8-update-xmlcatalog/">update-xmlcatalog</a></b>(8). Using the &quot;root&quot; or &quot;package&quot; commands, a type of &quot;public&quot; will general &quot;delegatePublic&quot; statements in the applicable catalog file. Generally you will want to use the types &quot;public&quot; for any formal public identifiers, and &quot;system&quot; for any files on the local filesystem or URLs. &quot;uri&quot; is only used for non-local files which are not part of the external document subset, e.g., they are not used for entities or DTDs.</p>
<p><b>dh_installxmlcatalogs</b> automatically adds maintainer script snippets for the registration and unregistration of the listed XML entities in the XML catalog system (unless <b>-n</b> is used).	A dependency on the <b>xml-core</b> package will be added to &quot;${misc:Depends}&quot;, so be sure to use that variable in the file <i>debian/control</i>. See <b><a href="/docs/linux/man/1-dh_installdeb/">dh_installdeb</a></b>(1) for an explanation of Debhelper maintainer script snippets.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--noscripts</b></dt> 
<dd>Do not modify <i>postinst</i>/<i>postrm</i>/<i>prerm</i> scripts.</dd>
</dl> <h2>NOTES</h2>
<p>Note that this command is not idempotent. &quot;dh_clean -k&quot; should be called between invocations of this command. Otherwise, it may cause multiple instances of the same text to be added to maintainer scripts.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p><i>/usr/share/doc/xml-core/</i></p> <h2>AUTHOR</h2>
<p><b>Ardo van Rangelrooij</b> &lt;ardo@debian.org&gt;</p>
<p><b>Adam Di Carlo</b> &lt;aph@debian.org&gt;</p>

---

title: "xmlcatalog(1)"
name: "xmlcatalog"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmlcatalog/"
description: "xmlcatalog – Command line tool to parse and manipulate XML or SGML catalog files."
---

<p>xmlcatalog – Command line tool to parse and manipulate XML or SGML catalog files.</p> <h2>SYNOPSIS</h2>
<pre><code>xmlcatalog [--sgml | --shell |
    --convert | --create |
    --del VALUE(S) |
    [ --add TYPE ORIG REPLACE  | --add FILENAME]
    | --noout | --no-super-update |
    [-v | --verbose]] {CATALOGFILE}
    {ENTITIES...}</code></pre><h2>DESCRIPTION</h2>
<p><b>xmlcatalog</b> is a command line application allowing users to monitor and manipulate XML and SGML catalogs. It is included in <b><a href="/docs/linux/man/3-libxml/">libxml</a></b>(3).</p>
<p>Its functions can be invoked from a single command from the command line, or it can perform multiple functions in interactive mode. It can operate on both XML and SGML files.</p> <h2>OPTIONS</h2>
<p><b>xmlcatalog</b> accepts the following options (in alphabetical order):</p>
<p><b>--add </b><b></b><i>TYPE</i><b> </b><b></b><i>ORIG</i><b> </b><b></b><i>REPLACE</i><b> </b></p>
<p>Add an entry to CATALOGFILE. <i>TYPE</i> indicates the type of entry. Possible types are: <i>public</i>, <i>system</i>, <i>uri</i>, <i>rewriteSystem</i>, <i>rewriteURI</i>, <i>delegatePublic</i>, <i>delegateSystem</i>, <i>delegateURI</i>, <i>nextCatalog</i>. <i>ORIG</i> is the original reference to be replaced, and <i>REPLACE</i> is the URI of the replacement entity to be used. The <b>--add</b> option will not overwrite CATALOGFILE, outputting to stdout, unless <b>--noout</b> is used. The <b>--add</b> will always take three parameters even if some of the XML catalog constructs will have only a single argument.</p>
<p><b>--add </b><b></b><i>FILENAME</i></p>
<p>If the <b>--add</b> option is used following the <b>--sgml</b> option, only a single argument, a <i>FILENAME</i>, is used. This is used to add the name of a catalog file to an SGML supercatalog, a file that contains references to other included SGML catalog files.</p>
<p><b>--convert</b></p>
<p>Convert SGML catalog to XML.</p>
<p><b>--create</b></p>
<p>Create a new XML catalog. Outputs to stdout, ignoring <i>filename</i> unless <b>--noout</b> is used, in which case it creates a new catalog file <i>filename</i>.</p>
<p><b>--del </b><b></b><i>VALUE(S)</i></p>
<p>Remove entries from <i>CATALOGFILE</i> matching <i>VALUE(S)</i>. The <b>--del</b> option will not overwrite <i>CATALOGFILE</i>, outputting to stdout, unless <b>--noout</b> is used.</p>
<p><b>--noout</b></p>
<p>Save output to the named file rather than outputting to stdout.</p>
<p><b>--no-super-update</b></p>
<p>Do not update the SGML super catalog.</p>
<p><b>--shell</b></p>
<p>Run a shell allowing interactive queries on catalog file <i>CATALOGFILE</i>. For the set of available commands see the section called “SHELL COMMANDS”.</p>
<p><b>--sgml</b></p>
<p>Uses SGML super catalogs for <b>--add</b> and <b>--del</b> options.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Output debugging information.</p>
<p>Invoking <b>xmlcatalog</b> non-interactively without a designated action (imposed with options like <b>--add</b>) will result in a lookup of the catalog entry for <i>ENTITIES</i> in the catalog denoted with <i>CATALOGFILE</i>. The corresponding entries will be output to the command line. This mode of operation, together with <b>--shell</b> mode and non-modifying (i.e. without <b>--noout</b>) direct actions, allows for a special shortcut of the void <i>CATALOGFILE</i> specification (possibly expressed as &quot;&quot; in the shell environment) appointing the default system catalog. That simplifies the handling when its exact location is irrelevant but the respective built-in still needs to be consulted.</p> <h2>SHELL COMMANDS</h2>
<p>Invoking <b>xmlcatalog</b> with the <b>--shell </b><b></b><i>CATALOGFILE</i> option opens a command line shell allowing interactive access to the catalog file identified by <i>CATALOGFILE</i>. Invoking the shell provides a command line prompt after which the following commands (described in alphabetical order) can be entered.</p>
<p><b>add </b><b></b><i>TYPE</i><b> </b><b></b><i>ORIG</i><b> </b><b></b><i>REPLACE</i><b> </b></p>
<p>Add an entry to the catalog file. <i>TYPE</i> indicates the type of entry. Possible types are: <i>public</i>, <i>system</i>, <i>uri</i>, <i>rewriteSystem</i>, <i>rewriteURI</i>, <i>delegatePublic</i>, <i>delegateSystem</i>, <i>delegateURI</i>, <i>nextCatalog</i>. <i>ORIG</i> is the original reference to be replaced, and <i>REPLACE</i> is the URI of the replacement entity to be used. The <b>--add</b> option will not overwrite CATALOGFILE, outputting to stdout, unless <b>--noout</b> is used. The <b>--add</b> will always take three parameters even if some of the XML catalog constructs will have only a single argument.</p>
<p><b>debug</b></p>
<p>Print debugging statements showing the steps <b>xmlcatalog</b> is executing.</p>
<p><b>del </b><b></b><i>VALUE(S)</i></p>
<p>Remove the catalog entry corresponding to <i>VALUE(S)</i>.</p>
<p><b>dump</b></p>
<p>Print the current catalog.</p>
<p><b>exit</b></p>
<p>Quit the shell.</p>
<p><b>public </b><b></b><i>PUBLIC-ID</i></p>
<p>Execute a Formal Public Identifier lookup of the catalog entry for <i>PUBLIC-ID</i>. The corresponding entry will be output to the command line.</p>
<p><b>quiet</b></p>
<p>Stop printing debugging statements.</p>
<p><b>system </b><b></b><i>SYSTEM-ID</i></p>
<p>Execute a Formal Public Identifier lookup of the catalog entry for <i>SYSTEM-ID</i>. The corresponding entry will be output to the command line.</p> <h2>ENVIRONMENT</h2>
<p><b>XML_CATALOG_FILES</b></p>
<p>XML catalog behavior can be changed by redirecting queries to the user's own set of catalogs. This can be done by setting the <b>XML_CATALOG_FILES</b> environment variable to a space-separated list of catalogs. Use percent-encoding to escape spaces or other characters. An empty variable should deactivate loading the default catalog from /etc/xml/catalog or, more specifically, ${sysconfdir}/xml/catalog.</p> <h2>DIAGNOSTICS</h2>
<p><b>xmlcatalog</b> return codes provide information that can be used when calling it from scripts.</p>
<p><b>0</b></p>
<p>No error</p>
<p><b>1</b></p>
<p>Failed to remove an entry from the catalog</p>
<p><b>2</b></p>
<p>Failed to save to the catalog, check file permissions</p>
<p><b>3</b></p>
<p>Failed to add an entry to the catalog</p>
<p><b>4</b></p>
<p>Failed to look up an entry in the catalog</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libxml/">libxml</a></b>(3)</p>
<p>More information can be found at</p>

<p>•<b><a href="/docs/linux/man/3-libxml/">libxml</a></b>(3) web page <b>https://gitlab.gnome.org/GNOME/libxml2</b></p>

<p>•<b><a href="/docs/linux/man/3-libxml/">libxml</a></b>(3) catalog support web page at <b>https://gitlab.gnome.org/GNOME/libxml2/-/wikis/Catalog-support</b></p>

<p>•James Clark's SGML catalog page <b>http://www.jclark.com/sp/catalog.htm</b></p>

<p>•OASIS XML catalog specification <b>http://www.oasis-open.org/committees/entity/spec.html</b></p>
 <h2>AUTHOR</h2>
<p><b>John Fleck</b> &lt;jfleck@inkstain.net&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001, 2004</p>

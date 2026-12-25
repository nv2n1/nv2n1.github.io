---
title: "update-xmlcatalog(8)"
name: "update-xmlcatalog"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-xmlcatalog/"
description: "update-xmlcatalog – maintain XML catalog files"
---

<p>update-xmlcatalog – maintain XML catalog files</p> <h2>SYNOPSIS</h2>
<p>update-xmlcatalog --add --root --package package --type type --id id</p><p>update-xmlcatalog --del --root --package package --type type --id id</p><p>update-xmlcatalog --add --package package --local local --type type --id id</p><p>update-xmlcatalog --del --package package --local local --type type --id id</p><p>update-xmlcatalog --add --local local --file file --type type --id id</p><p>update-xmlcatalog --del --local local --file file --type type --id id</p><p>update-xmlcatalog --help</p><h2>DESCRIPTION</h2>
<p><b>update-xmlcatalog</b> add entries to and removes entries from the root XML catalog file, a package XML catalog file or a local XML catalog file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--add</b></dt> 
<dd>Adds the entry to the root XML catalog file, a package XML catalog file or a local XML catalog file. If the XML catalog file does not exist yet, it is automatically created.</dd> 
<dt><b>--del</b></dt> 
<dd>Deletes the entry from the root XML catalog file, the package XML catalog file or the local XML catalog file. A resulting empty XML catalog is not automatically deleted from the filesystem.</dd> 
<dt><b>--file</b> <i>file</i></dt> 
<dd>Indicates a local filename.</dd> 
<dt><b>--id</b> <i>id</i></dt> 
<dd>Indicates the XML catalog file entry identifier.</dd> 
<dt><b>--local</b> <i>local</i></dt> 
<dd>Indicates a local XML catalog file.</dd> 
<dt><b>--package</b> <i>package</i></dt> 
<dd>Indicates a package XML catalog file.</dd> 
<dt><b>--root</b></dt> 
<dd>Indicates the root XML catalog file.</dd> 
<dt><b>--type</b> <i>type</i></dt> 
<dd>Indicates the XML catalog file entry type (public, system, uri).</dd> 
<dt><b>--help</b></dt> 
<dd>Displays the usage information.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Optional switch to make a verbose output.</dd> 
<dt><b>--sort</b></dt> 
<dd>Optional switch to sort the manipulated catalog content. <p>Tip: To sort a catalog without adding or removing an item, just add an already existing item to the catalog.</p> </dd>
</dl> <h2>NOTES</h2>
<p><b>update-xmlcatalog</b> is the de-facto standard tool to be used to maintain XML catalog files on a Debian system, similar to that <b><a href="/docs/linux/man/8-update-catalog/">update-catalog</a></b>(8) is the standard tool to be used to main SGML catalog files on a Debian system. A Debian XML Policy document to this effect is currently under development.</p>
<p><b>update-xmlcatalog</b> and <b><a href="/docs/linux/man/1-xmlcatalog/">xmlcatalog</a></b>(1) are incompatible. The former has an internal database of all the entries in all the XML catalog files it maintains and regenerates the indicated XML catalog file completely from scratch upon an update. The latter updates the indicated XML catalog file directly. This means that any change made to an XML catalog file using <b><a href="/docs/linux/man/1-xmlcatalog/">xmlcatalog</a></b>(1) is overwritten the next time that XML catalog file is updated using <b>update-xmlcatalog</b>.</p> <h2>SEE ALSO</h2>
<p><i>/usr/share/doc/xml-core/README.Debian</i></p> <h2>AUTHOR</h2>
<p><b>Ardo van Rangelrooij</b> &lt;ardo@debian.org&gt;</p>

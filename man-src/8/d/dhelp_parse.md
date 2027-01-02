---
title: "dhelp_parse(8)"
name: "dhelp_parse"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dhelp_parse/"
description: "dhelp_parse – Debian online help parser"
---

<p>dhelp_parse – Debian online help parser</p> <h2>SYNOPSIS</h2>
<pre><code>dhelp_parse [ -r | -i | -a doc-base_file | -d doc-base_file ]</code></pre><h2>DESCRIPTION</h2>
<p>This program is used by package developers to register the documents included in a package.</p>
<p>In most cases it is called by <b>install-docs</b> (see <b>doc-base</b> package), which in turn is called from the postinst and prerm scripts of a Debian package.</p>
<p>An index of the registered documents is written in the directory <i>/usr/share/doc/HTML</i></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h,--help</b></dt> 
<dd>Displays the help page.</dd> 
<dt><b>-a</b></dt> 
<dd>Adds the documentation found in the given <i>doc-base</i> files to the dhelp database.</dd> 
<dt><b>-d</b></dt> 
<dd>Deletes the documentation found in the given <i>doc-base</i> files from the dhelp database.</dd> 
<dt><b>-i</b></dt> 
<dd>Does an incremental update of the documents index for all documentation added with the -a switch after the last index update.</dd> 
<dt><b>-r</b></dt> 
<dd>Ignored, kept for compatibility.  </dd>
</dl> <h2>PACKAGE DEVELOPERS</h2>
<p>You should usually rely on <b>install-docs</b> to do the work for you, but if for some reason you want to use <b>dhelp_parse</b> directly (not recommended!), you have to call it like this:</p>
 <h3>postinst</h3>
<p>if [ -x /usr/sbin/dhelp_parse ]; then <br/> dhelp_parse -a /var/lib/doc-base/documents/foo <br/> fi</p>
 <h3>prerm</h3>
<p>if [ -x /usr/sbin/dhelp_parse ]; then <br/> dhelp_parse -d /var/lib/doc-base/documents/foo <br/> fi</p>
<p>Note that <i>/var/lib/doc-base/documents/foo</i> has to be a valid <b>doc-base</b> file (see <b>doc-base</b> documentation).</p>
 <h2>SEE ALSO</h2>
<p>dhelp(1), <a href="/docs/linux/man/8-install-docs/">install-docs</a>(8)</p> <h2>AUTHOR</h2>
<p>This package was written by Esteban Manchado Velázquez (zoso@debian.org).</p>

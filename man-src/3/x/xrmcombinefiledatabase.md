---
title: "xrmcombinefiledatabase(3)"
name: "xrmcombinefiledatabase"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xrmcombinefiledatabase/"
description: "XrmMergeDatabases, XrmCombineDatabase, XrmCombineFileDatabase – merge resource databases"
---

<p>XrmMergeDatabases, XrmCombineDatabase, XrmCombineFileDatabase – merge resource databases</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Xresource.h&gt;</p>
<p>void XrmMergeDatabases(XrmDatabase <i>source_db</i>, XrmDatabase *<i>target_db</i>);</p>
<p>void XrmCombineDatabase(XrmDatabase <i>source_db</i>, XrmDatabase *<i>target_db</i>, Bool <i>override</i>);</p>
<p>Status XrmCombineFileDatabase(_Xconst char *<i>filename</i>, XrmDatabase *<i>target_db</i>, Bool <i>override</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>source_db</i></dt> 
<dd>Specifies the resource database that is to be merged into the target database.</dd> 
<dt><i>target_db</i></dt> 
<dd>Specifies the resource database into which the source database is to be merged.</dd> 
<dt><i>filename</i></dt> 
<dd>Specifies the resource database file name.</dd> 
<dt><i>override</i></dt> 
<dd>Specifies whether source entries override target ones.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Calling the <b>XrmMergeDatabases</b> function is equivalent to calling the <b>XrmCombineDatabase</b> function with an override argument of <b>True</b>.</p>
<p>The <b>XrmCombineDatabase</b> function merges the contents of one database into another. If the same specifier is used for an entry in both databases, the entry in the source_db will replace the entry in the target_db if override is <b>True</b>; otherwise, the entry in source_db is discarded. If target_db contains NULL, <b>XrmCombineDatabase</b> simply stores source_db in it. Otherwise, source_db is destroyed by the merge, but the database pointed to by target_db is not destroyed. The database entries are merged without changing values or types, regardless of the locales of the databases. The locale of the target database is not modified.</p>
<p>The <b>XrmCombineFileDatabase</b> function merges the contents of a resource file into a database. If the same specifier is used for an entry in both the file and the database, the entry in the file will replace the entry in the database if override is <b>True</b>; otherwise, the entry in the file is discarded. The file is parsed in the current locale. If the file cannot be read, a zero status is returned; otherwise, a nonzero status is returned. If target_db contains NULL, <b>XrmCombineFileDatabase</b> creates and returns a new database to it. Otherwise, the database pointed to by target_db is not destroyed by the merge. The database entries are merged without changing values or types, regardless of the locale of the database. The locale of the target database is not modified.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xrmgetresource/">XrmGetResource</a></b>(3), <b><a href="/docs/linux/man/3-xrminitialize/">XrmInitialize</a></b>(3), <b><a href="/docs/linux/man/3-xrmputresource/">XrmPutResource</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>

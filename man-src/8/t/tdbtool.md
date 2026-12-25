---
title: "tdbtool(8)"
name: "tdbtool"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tdbtool/"
description: "tdbtool – manipulate the contents TDB files"
---

<p>tdbtool – manipulate the contents TDB files</p> <h2>SYNOPSIS</h2>
<p>tdbtool</p><p>tdbtool [-l] TDBFILE [COMMANDS...]</p><h2>DESCRIPTION</h2>
<p>This tool is part of the <b>samba</b>(1) suite.</p>
<p><b>tdbtool</b> a tool for displaying and altering the contents of Samba TDB (Trivial DataBase) files. Each of the commands listed below can be entered interactively or provided on the command line.</p> <h2>OPTIONS</h2>
<p>-l</p>
<p>This options disables any locking, by passing TDB_NOLOCK to tdb_open_ex(). Only use this for database files which are not used by any other process! And also only if it is otherwise not possible to open the database, e.g. databases which were created with mutex locking.</p> <h2>COMMANDS</h2>
<p><b>create</b> <i>TDBFILE</i></p>
<p>Create a new database named <i>TDBFILE</i>.</p>
<p><b>open</b> <i>TDBFILE</i></p>
<p>Open an existing database named <i>TDBFILE</i>.</p>
<p><b>erase</b></p>
<p>Erase the current database.</p>
<p><b>dump</b></p>
<p>Dump the current database as strings.</p>
<p><b>cdump</b></p>
<p>Dump the current database as connection records.</p>
<p><b>keys</b></p>
<p>Dump the current database keys as strings.</p>
<p><b>hexkeys</b></p>
<p>Dump the current database keys as hex values.</p>
<p><b>info</b></p>
<p>Print summary information about the current database.</p>
<p><b>insert</b> <i>KEY</i> <i>DATA</i></p>
<p>Insert a record into the current database.</p>
<p><b>move</b> <i>KEY</i> <i>TDBFILE</i></p>
<p>Move a record from the current database into <i>TDBFILE</i>.</p>
<p><b>store</b> <i>KEY</i> <i>DATA</i></p>
<p>Store (replace) a record in the current database.</p>
<p><b>storehex</b> <i>KEY</i> <i>DATA</i></p>
<p>Store (replace) a record in the current database where key and data are in hex format.</p>
<p><b>show</b> <i>KEY</i></p>
<p>Show a record by key.</p>
<p><b>delete</b> <i>KEY</i></p>
<p>Delete a record by key.</p>
<p><b>list</b></p>
<p>Print the current database hash table and free list.</p>
<p><b>free</b></p>
<p>Print the current database and free list.</p>
<p><b>!</b> <i>COMMAND</i></p>
<p>Execute the given system command.</p>
<p><b>first</b></p>
<p>Print the first record in the current database.</p>
<p><b>next</b></p>
<p>Print the next record in the current database.</p>
<p><b>check</b></p>
<p>Check the integrity of the current database.</p>
<p><b>repack</b></p>
<p>Repack a database using a temporary file to remove fragmentation.</p>
<p><b>quit</b></p>
<p>Exit <b>tdbtool</b>.</p> <h2>CAVEATS</h2>
<p>The contents of the Samba TDB files are private to the implementation and should not be altered with <b>tdbtool</b>.</p> <h2>VERSION</h2>
<p>This man page is correct for version 3.6 of the Samba suite.</p> <h2>EXIT STATUS</h2>
<p>The tdbtool program returns 0 if the operation succeeded, or 1 if the operation failed.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>

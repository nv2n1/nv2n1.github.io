---
title: "pop3d_udb(3)"
name: "pop3d_udb"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pop3d_udb/"
description: "pop3d::udb – Simple user database for pop3d"
---

<p>pop3d::udb – Simple user database for pop3d</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require pop3d::udb ?1.0.1?</p><p>::pop3d::udb::new ?dbName?</p><p>dbName option ?arg arg ...?</p><p>dbName destroy</p><p>dbName add user pwd storage</p><p>dbName remove user</p><p>dbName rename user newName</p><p>dbName lookup user</p><p>dbName exists user</p><p>dbName who</p><p>dbName save ?file?</p><p>dbName read file</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The package <b>pop3d::udb</b> provides simple in memory databases which can be used in conjunction with the pop3 server core provided by the package <b>pop3d</b>. The databases will use the names of users as keys and associates passwords and storage references with them.</p>
<p>Objects created by this package can be directly used in the authentication callback of pop3 servers following the same interface as servers created by the package <b>pop3d</b>.</p>
<dl> 
<dt><b>::pop3d::udb::new</b> ?<i>dbName</i>?</dt> 
<dd>This command creates a new database object with an associated global Tcl command whose name is <i>dbName</i>.</dd>
</dl>
<p>The command <b>dbName</b> may be used to invoke various operations on the database. It has the following general form:</p>
<dl> 
<dt><b>dbName</b> <i>option</i> ?<i>arg arg ...</i>?</dt> 
<dd><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command.</dd>
</dl>
<p>The following commands are possible for database objects:</p>
<dl> 
<dt><i>dbName</i> <b>destroy</b></dt> 
<dd>Destroys the database object.</dd> 
<dt><i>dbName</i> <b>add</b> <i>user pwd storage</i></dt> 
<dd>Add a new user or changes the data of an existing user. Stores <i>password</i> and <i>storage</i> reference for the given <i>user</i>.</dd> 
<dt><i>dbName</i> <b>remove</b> <i>user</i></dt> 
<dd>Removes the specified <i>user</i> from the database.</dd> 
<dt><i>dbName</i> <b>rename</b> <i>user newName</i></dt> 
<dd>Changes the name of the specified <i>user</i> to <i>newName</i>.</dd> 
<dt><i>dbName</i> <b>lookup</b> <i>user</i></dt> 
<dd>Searches the database for the specified <i>user</i> and returns a two-element list containing the associated password and storage reference, in this order. Throws an error if the user could not be found. This is the interface as expected by the authentication callback of package <b>pop3d</b>.</dd> 
<dt><i>dbName</i> <b>exists</b> <i>user</i></dt> 
<dd>Returns true if the specified <i>user</i> is known to the database, else false.</dd> 
<dt><i>dbName</i> <b>who</b></dt> 
<dd>Returns a list of users known to the database.</dd> 
<dt><i>dbName</i> <b>save</b> ?<i>file</i>?</dt> 
<dd>Saves the contents of the database into the given <i>file</i>. If the file is not specified the system will use the path last used in a call to <i>dbName</i> <b>read</b>. The generated file can be read by the <b>read</b> method.</dd> 
<dt><i>dbName</i> <b>read</b> <i>file</i></dt> 
<dd>Reads the specified <i>file</i> and adds the contained user definitions to the database. As the file is actually <b>source</b>'d a safe interpreter is employed to safeguard against malicious code. This interpreter knows the <b>add</b> command for adding users and their associated data to this database. This command has the same argument signature as the method <b>add</b>. The path of the <i>file</i> is remembered internally so that it can be used in the next call of <i>dbName</i> <b>save</b> without an argument.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>pop3d</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>internet, network, pop3, protocol</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2002 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>

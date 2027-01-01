---
title: "pop3d_dbox(3)"
name: "pop3d_dbox"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pop3d_dbox/"
description: "pop3d::dbox – Simple mailbox database for pop3d"
---

<p>pop3d::dbox – Simple mailbox database for pop3d</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require pop3d::dbox ?1.0.3?</p><p>::pop3d::dbox::new ?dbName?</p><p>dbName option ?arg arg ...?</p><p>dbName destroy</p><p>dbName base base</p><p>dbName add mbox</p><p>dbName remove mbox</p><p>dbName move old new</p><p>dbName list</p><p>dbName exists mbox</p><p>dbName locked mbox</p><p>dbName lock mbox</p><p>dbName unlock mbox</p><p>dbName stat mbox</p><p>dbName size mbox ?msgId?</p><p>dbName dele mbox msgList</p><p>storageCmd get mbox msgId</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The package <b>pop3d::dbox</b> provides simple/basic mailbox management facilities. Each mailbox object manages a single base directory whose subdirectories represent the managed mailboxes. Mails in a mailbox are represented by files in a mailbox directory, where each of these files contains a single mail, both headers and body, in RFC 822 (<i>http://www.rfc-editor.org/rfc/rfc822.txt</i>) conformant format.</p>
<p>Any mailbox object following the interface described below can be used in conjunction with the pop3 server core provided by the package <b>pop3d</b>. It is especially possible to directly use the objects created by this package in the storage callback of pop3 servers following the same interface as servers created by the package <b>pop3d</b>.</p>
<dl> 
<dt><b>::pop3d::dbox::new</b> ?<i>dbName</i>?</dt> 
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
<dd>Destroys the mailbox database and all transient data. The directory associated with the object is not destroyed.</dd> 
<dt><i>dbName</i> <b>base</b> <i>base</i></dt> 
<dd>Defines the base directory containing the mailboxes to manage. If this method is not called none of the following methods will work.</dd> 
<dt><i>dbName</i> <b>add</b> <i>mbox</i></dt> 
<dd>Adds a mailbox of name <i>mbox</i> to the database. The name must be a valid path component.</dd> 
<dt><i>dbName</i> <b>remove</b> <i>mbox</i></dt> 
<dd>Removes the mailbox specified through <i>mbox</i>, and the mails contained therein, from the database. This method will fail if the specified mailbox is locked.</dd> 
<dt><i>dbName</i> <b>move</b> <i>old new</i></dt> 
<dd>Changes the name of the mailbox <i>old</i> to <i>new</i>.</dd> 
<dt><i>dbName</i> <b>list</b></dt> 
<dd>Returns a list containing the names of all mailboxes in the directory associated with the database.</dd> 
<dt><i>dbName</i> <b>exists</b> <i>mbox</i></dt> 
<dd>Returns true if the mailbox with name <i>mbox</i> exists in the database, or false if not.</dd> 
<dt><i>dbName</i> <b>locked</b> <i>mbox</i></dt> 
<dd>Checks if the mailbox specified through <i>mbox</i> is currently locked.</dd> 
<dt><i>dbName</i> <b>lock</b> <i>mbox</i></dt> 
<dd>This method locks the specified mailbox for use by a single connection to the server. This is necessary to prevent havoc if several connections to the same mailbox are open. The complementary method is <b>unlock</b>. The command will return true if the lock could be set successfully or false if not.</dd> 
<dt><i>dbName</i> <b>unlock</b> <i>mbox</i></dt> 
<dd>This is the complementary method to <b>lock</b>, it revokes the lock on the specified mailbox.</dd> 
<dt><i>dbName</i> <b>stat</b> <i>mbox</i></dt> 
<dd>Determines the number of messages in the specified mailbox and returns this number. This method fails if the mailbox <i>mbox</i> is not locked.</dd> 
<dt><i>dbName</i> <b>size</b> <i>mbox</i> ?<i>msgId</i>?</dt> 
<dd>Determines the size of the message specified through its id in <i>msgId</i>, in bytes, and returns this number. The command will return the size of the whole maildrop if no message id was specified. If specified the <i>msgId</i> has to be in the range &quot;1 ... [<i>dbName</i> <b>stat</b>]&quot; or this call will fail. If <b>stat</b> was not called before this call, <b>size</b> will assume that there are zero messages in the mailbox.</dd> 
<dt><i>dbName</i> <b>dele</b> <i>mbox msgList</i></dt> 
<dd>Deletes the messages whose numeric ids are contained in the <i>msgList</i> from the mailbox specified via <i>mbox</i>. The <i>msgList</i> must not be empty or this call will fail. The numeric ids in <i>msgList</i> have to be in the range &quot;1 ... [<i>dbName</i> <b>stat</b>]&quot; or this call will fail. If <b>stat</b> was not called before this call, <b>dele</b> will assume that there are zero messages in the mailbox.</dd> 
<dt><i>storageCmd</i> <b>get</b> <i>mbox</i> <i>msgId</i></dt> 
<dd>Returns a handle for the specified message. This handle is a mime token following the interface described in the documentation of package <b>mime</b>. The token is <i>read-only</i>. In other words, the caller is allowed to do anything with the token except to modify it. The <i>msgId</i> has to be in the range &quot;1 ... [<i>dbName</i> <b>stat</b>]&quot; or this call will fail. If <b>stat</b> was not called before this call, <b>get</b> will assume that there are zero messages in the mailbox.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>pop3d</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>internet, network, pop3, protocol, rfc 822</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2002 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>

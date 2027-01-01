---
title: "pop3d(3)"
name: "pop3d"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pop3d/"
description: "pop3d – Tcl POP3 server implementation"
---

<p>pop3d – Tcl POP3 server implementation</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require pop3d ?1.2.0?</p><p>::pop3d::new ?serverName?</p><p>serverName option ?arg arg ...?</p><p>serverName up</p><p>serverName down</p><p>serverName destroy ?mode?</p><p>serverName configure</p><p>serverName configure -option</p><p>serverName configure -option value...</p><p>serverName cget -option</p><p>serverName conn list</p><p>serverName conn state id</p><p>authCmd exists name</p><p>authCmd lookup name</p><p>storageCmd dele mbox msgList</p><p>storageCmd lock mbox</p><p>storageCmd unlock mbox</p><p>storageCmd size mbox ?msgId?</p><p>storageCmd stat mbox</p><p>storageCmd get mbox msgId</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>::pop3d::new</b> ?<i>serverName</i>?</dt> 
<dd>This command creates a new server object with an associated global Tcl command whose name is <i>serverName</i>.</dd>
</dl>
<p>The command <b>serverName</b> may be used to invoke various operations on the server. It has the following general form:</p>
<dl> 
<dt><b>serverName</b> <i>option</i> ?<i>arg arg ...</i>?</dt> 
<dd><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command.</dd>
</dl>
<p>A pop3 server can be started on any port the caller has permission for from the operating system. The default port will be 110, which is the port defined by the standard specified in RFC 1939 (<i>http://www.rfc-editor.org/rfc/rfc1939.txt</i>). After creating, configuring and starting a the server object will listen for and accept connections on that port and handle them according to the POP3 protocol.</p>
<p><i>Note:</i> The server provided by this module will handle only the basic protocol by itself. For the higher levels of user authentication and handling of the actual mailbox contents callbacks will be invoked.</p>
<p>The following commands are possible for server objects:</p>
<dl> 
<dt><i>serverName</i> <b>up</b></dt> 
<dd>After this call the server will listen for connections on its configured port.</dd> 
<dt><i>serverName</i> <b>down</b></dt> 
<dd>After this call the server will stop listening for connections. This does not affect existing connections.</dd> 
<dt><i>serverName</i> <b>destroy</b> ?<i>mode</i>?</dt> 
<dd>Destroys the server object. Currently open connections are handled depending on the chosen mode. The provided <i>mode</i>s are:</dd>
</dl> <dl> 
<dt><b>kill</b></dt> 
<dd>Destroys the server immediately, and forcefully closes all currently open connections. This is the default mode.</dd> 
<dt><b>defer</b></dt> 
<dd>Stops the server from accepting new connections and will actually destroy it only after the last of the currently open connections for the server is closed.</dd>
</dl> <dl> 
<dt><i>serverName</i> <b>configure</b></dt> 
<dd>Returns a list containing all options and their current values in a format suitable for use by the command <b>array set</b>. The options themselves are described in section <b>Options</b>.</dd> 
<dt><i>serverName</i> <b>configure</b> <i>-option</i></dt> 
<dd>Returns the current value of the specified option. This is an alias for the method <b>cget</b>. The options themselves are described in section <b>Options</b>.</dd> 
<dt><i>serverName</i> <b>configure</b> <i>-option value</i>...</dt> 
<dd>Sets the specified option to the provided value. The options themselves are described in section <b>Options</b>.</dd> 
<dt><i>serverName</i> <b>cget</b> <i>-option</i></dt> 
<dd>Returns the current value of the specified option. The options themselves are described in section <b>Options</b>.</dd> 
<dt><i>serverName</i> <b>conn</b> list</dt> 
<dd>Returns a list containing the ids of all connections currently open.</dd> 
<dt><i>serverName</i> <b>conn</b> state <i>id</i></dt> 
<dd>Returns a list suitable for [<b>array set</b>] containing the state of the connection referenced by <i>id</i>.</dd>
</dl> <h2>OPTIONS</h2>
<p>The following options are available to pop3 server objects.</p>
<dl> 
<dt><b>-port</b> <i>port</i></dt> 
<dd>Defines the <i>port</i> to listen on for new connections. Default is 110. This option is a bit special. If <i>port</i> is set to &quot;0&quot; the server, or rather the operating system, will select a free port on its own. When querying <b>-port</b> the id of this chosen port will be returned. Changing the port while the server is up will neither change the returned value, nor will it change on which port the server is listening on. Only after resetting the server via a call to <b>down</b> followed by a call to <b>up</b> will the new port take effect. It is at that time that the value returned when querying <b>-port</b> will change too.</dd> 
<dt><b>-auth</b> <i>command</i></dt> 
<dd>Defines a <i>command</i> prefix to call whenever the authentication of a user is required. If no such command is specified the server will reject all users. The interface which has to be provided by the command prefix is described in section <b>Authentication</b>.</dd> 
<dt><b>-storage</b> <i>command</i></dt> 
<dd>Defines a <i>command</i> prefix to call whenever the handling of mailbox contents is required. If no such command is specified the server will claim that all mailboxes are empty. The interface which has to be provided by the command prefix is described in section <b>Mailboxes</b>.</dd> 
<dt><b>-socket</b> <i>command</i></dt> 
<dd>Defines a <i>command</i> prefix to call for opening the listening socket. This can be used to make the pop3 server listen on a SSL socket as provided by the <b>tls</b> package, see the command <b>tls::socket</b>.</dd>
</dl> <h2>AUTHENTICATION</h2>
<p>Here we describe the interface which has to be provided by the authentication callback so that pop3 servers following the interface of this module are able to use it.</p>
<dl> 
<dt><i>authCmd</i> <b>exists</b> <i>name</i></dt> 
<dd>This method is given a user<i>name</i> and has to return a boolean value telling whether or not the specified user exists.</dd> 
<dt><i>authCmd</i> <b>lookup</b> <i>name</i></dt> 
<dd>This method is given a user<i>name</i> and has to return a two-element list containing the password for this user and a storage reference, in this order. <p>The storage reference is passed unchanged to the storage callback, see sections <b>Options</b> and <b>Mailboxes</b> for either the option defining it and or the interface to provide, respectively.</p> </dd>
</dl> <h2>MAILBOXES</h2>
<p>Here we describe the interface which has to be provided by the storage callback so that pop3 servers following the interface of this module are able to use it. The <i>mbox</i> argument is the storage reference as returned by the <b>lookup</b> method of the authentication command, see section <b>Authentication</b>.</p>
<dl> 
<dt><i>storageCmd</i> <b>dele</b> <i>mbox</i> <i>msgList</i></dt> 
<dd>Deletes the messages whose numeric ids are contained in the <i>msgList</i> from the mailbox specified via <i>mbox</i>.</dd> 
<dt><i>storageCmd</i> <b>lock</b> <i>mbox</i></dt> 
<dd>This method locks the specified mailbox for use by a single connection to the server. This is necessary to prevent havoc if several connections to the same mailbox are open. The complementary method is <b>unlock</b>. The command will return true if the lock could be set successfully or false if not.</dd> 
<dt><i>storageCmd</i> <b>unlock</b> <i>mbox</i></dt> 
<dd>This is the complementary method to <b>lock</b>, it revokes the lock on the specified mailbox.</dd> 
<dt><i>storageCmd</i> <b>size</b> <i>mbox</i> ?<i>msgId</i>?</dt> 
<dd>Determines the size of the message specified through its id in <i>msgId</i>, in bytes, and returns this number. The command will return the size of the whole maildrop if no message id was specified.</dd> 
<dt><i>storageCmd</i> <b>stat</b> <i>mbox</i></dt> 
<dd>Determines the number of messages in the specified mailbox and returns this number.</dd> 
<dt><i>storageCmd</i> <b>get</b> <i>mbox</i> <i>msgId</i></dt> 
<dd>Returns a handle for the specified message. This handle is a mime token following the interface described in the documentation of package <b>mime</b>. The pop3 server will use the functionality of the mime token to send the mail to the requestor at the other end of a pop3 connection.</dd>
</dl> <h2>SECURE MAIL TRANSFER</h2>
<p>The option <b>-socket</b> (see <b>Options</b>) enables users of the package to override how the server opens its listening socket. The envisioned main use is the specification of the <b>tls::socket</b> command, see package <b>tls</b>, to secure the communication.</p> <pre>	package require tls
	tls::init \
		...
	pop3d::new S -socket tls::socket
	...
</pre> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd><i>RFC 1939</i> [http://www.rfc-editor.org/rfc/rfc1939.txt]</dd> 
<dt>[2]</dt> 
<dd><i>RFC 2449</i> [http://www.rfc-editor.org/rfc/rfc2449.txt]</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>pop3d</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>internet, network, pop3, protocol, rfc 1939, secure, ssl, tls</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2002-2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2005 Reinhard Max  &lt;max@suse.de&gt;
</pre>

---

title: "gajim-remote(1)"
name: "gajim-remote"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gajim-remote/"
description: "gajim-remote – a remote control utility for gajim(1)"
---

<p>gajim-remote – a remote control utility for <b><a href="/docs/linux/man/1-gajim/">gajim</a></b>(1)</p> <h2>SYNOPSIS</h2>
<p>gajim-remote -h</p><p>gajim-remote command [arguments ...]</p><h2>DESCRIPTION</h2>
<p>gajim-remote is an application to control and communicate with a running instance of <b><a href="/docs/linux/man/1-gajim/">gajim</a></b>(1) via dbus.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Display the help</dd> 
<dt>--app-id APP_ID</dt> 
<dd>The application id of the running <b><a href="/docs/linux/man/1-gajim/">gajim</a></b>(1) instance</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt>list_contacts account</dt> 
<dd>Get all roster contacts</dd> 
<dt>list_accounts</dt> 
<dd>Get the list of accounts</dd> 
<dt>change_status {offline,online,away,xa,dnd} message account</dt> 
<dd>Change the status</dd> 
<dt>send_chat_message address message account</dt> 
<dd>Send a chat message to a contact</dd> 
<dt>send_groupchat_message address message account</dt> 
<dd>Send a chat message to a group chat</dd> 
<dt>account_info account</dt> 
<dd>Get account details</dd> 
<dt>get_status account</dt> 
<dd>Get the current status</dd> 
<dt>get_status_message account</dt> 
<dd>Get the current status message</dd> 
<dt>get_unread_msgs_number</dt> 
<dd>Get the unread message count</dd>
</dl> <h2>BUGS</h2>
<p>Please submit bugs at https://dev.gajim.org/gajim/gajim/issues.</p> <h2>SUPPORT</h2>
<p>You are welcome to join us at xmpp:gajim@conference.gajim.org?join.</p> <h2>COPYRIGHT</h2>
<p>gajim is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 3 only.</p>
<p>gajim is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHORS</h2>
<p>Philipp Hörist, Yann Leboulanger.</p>

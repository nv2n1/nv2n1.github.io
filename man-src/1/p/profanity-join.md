---
title: "profanity-join(1)"
name: "profanity-join"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-join/"
description: "/join – the Profanity /join command."
---

<p>/join – the Profanity /join command.</p>
 <h2>DESCRIPTION</h2>
<p>Join a chat room at the conference server. If no room is supplied, a generated name will be used with the format private-chat-[UUID]. If the domain part is not included in the room name, the account preference 'muc.service' will be used. If no nickname is specified the account preference 'muc.nick' will be used which by default is the localpart of your JID. If the room doesn't exist, and the server allows it, a new one will be created. If you join to a room often, you might also want to add a bookmark (see `/help bookmark`), which also allows to set a default nickname. In this case, you should use `/bookmark join`.</p>
 <h2>SYNOPSIS</h2>
<p>/join</p><p>/join &lt;room&gt; [nick &lt;nick&gt;] [password &lt;password&gt;]</p><h2>ARGUMENTS</h2>
<p><b>&lt;room&gt;</b></p>
<p>The chat room to join.</p>
<p><b>nick &lt;nick&gt;</b></p>
<p>Nickname to use in the room.</p>
<p><b>password &lt;password&gt;</b></p>
<p>Password if the room requires one.</p>
 <h2>EXAMPLES</h2>
<p>/join</p>

<p>/join profanity@rooms.dismail.de</p>

<p>/join profanity@rooms.dismail.de nick mynick</p>

<p>/join private@conference.jabber.org nick mynick password mypassword</p>

<p>/join mychannel</p>

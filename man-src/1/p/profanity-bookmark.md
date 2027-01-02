---
title: "profanity-bookmark(1)"
name: "profanity-bookmark"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-bookmark/"
description: "/bookmark – the Profanity /bookmark command."
---

<p>/bookmark – the Profanity /bookmark command.</p>
 <h2>DESCRIPTION</h2>
<p>Manage bookmarks and join bookmarked rooms. If you are in a chat room and no arguments are supplied to `/bookmark add`, autojoin is set to &quot;on&quot;. There is also an autojoin ignore list in case you want to autojoin in many clients but not on Profanity.</p>
 <h2>SYNOPSIS</h2>
<p>/bookmark</p><p>/bookmark list [&lt;jid&gt;]</p><p>/bookmark add [&lt;room&gt;] [nick &lt;nick&gt;] [password &lt;password&gt;] [name &lt;roomname&gt;] [autojoin on|off]</p><p>/bookmark update &lt;room&gt; [nick &lt;nick&gt;] [password &lt;password&gt;] [name &lt;roomname&gt;] [autojoin on|off]</p><p>/bookmark remove [&lt;room&gt;]</p><p>/bookmark join &lt;room&gt;</p><p>/bookmark invites on|off</p><p>/bookmark ignore</p><p>/bookmark ignore add &lt;jid&gt;</p><p>/bookmark ignore remove &lt;jid&gt;</p><h2>ARGUMENTS</h2>
<p><b>list [&lt;jid&gt;]</b></p>
<p>List all bookmarks. Or the details of one.</p>
<p><b>add [&lt;room&gt;]</b></p>
<p>Add a bookmark, passing no room will bookmark the current room, setting autojoin to &quot;on&quot;.</p>
<p><b>remove [&lt;room&gt;]</b></p>
<p>Remove a bookmark, passing no room will remove the bookmark for the current room, if one exists.</p>
<p><b>update &lt;room&gt;</b></p>
<p>Update the properties associated with a bookmark.</p>
<p><b>nick &lt;nick&gt;</b></p>
<p>Nickname used when joining the chat room.</p>
<p><b>password &lt;password&gt;</b></p>
<p>Password if required, may be stored in plaintext on your server.</p>
<p><b>name &lt;roomname&gt;</b></p>
<p>Optional name for the bookmark. By default localpart of the JID will be used.</p>
<p><b>autojoin on|off</b></p>
<p>Whether to join the room automatically on login.</p>
<p><b>join &lt;room&gt;</b></p>
<p>Join room using the properties associated with the bookmark.</p>
<p><b>invites on|off</b></p>
<p>Whether or not to bookmark accepted room invites, defaults to 'on'.</p>
<p><b>ignore add &lt;barejid&gt;</b></p>
<p>Add a bookmark to the autojoin ignore list.</p>
<p><b>ignore remove &lt;barejid&gt;</b></p>
<p>Remove a bookmark from the autojoin ignore list.</p>
 <h2>EXAMPLES</h2>
<p>/bookmark add room@example.com nick YOURNICK</p>

<p>/bookmark join room@example.com</p>

<p>/bookmark update room@example.com nick NEWNICK autojoin on</p>

<p>/bookmark ignore room@example.com</p>

<p>/bookmark list</p>

<p>/bookmark list room@example.com</p>

<p>/bookmark remove room@example.com</p>

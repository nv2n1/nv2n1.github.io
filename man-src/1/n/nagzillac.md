---
title: "nagzillac(1)"
name: "nagzillac"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nagzillac/"
description: "nagzillac – jabber relay bot client"
---

<p>nagzillac – jabber relay bot client</p> <h2>SYNOPSIS</h2>
<pre><code>nagzillac type^JID^message</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>nagzillac</b> command.</p>
<p><b>nagzillac</b> is the client for nagzilla that takes the data you hand it as argument and sends it over to the nagzilla daemon that will send the message along.</p> <h2>OPTIONS</h2>
<p><b>nagzillac</b> only takes one options that consists of three arguments. They are seperated by the carret character(`<i>^</i>'), although the last argument may contain carrets without any troubles. Here is an explenation of the different parts:</p>
<dl> 
<dt><b>type</b></dt> 
<dd>This is the type of the message. It can be either room (which will send the message to a jabber conference room) or chat (target should be a jabber ID).</dd> 
<dt><b>JID</b></dt> 
<dd>This is the target for the message. If you choose <i>room</i> type it has to be a conference room name or complete ID. A single room without any @ in it will get sent to the configured conference server. If you choose the <i>chat</i> type the JID has to be the jabber ID of the user to receive the message, either just the user part which will get added the jabber server as domain part, or a full jabber ID.</dd> 
<dt><b>message</b></dt> 
<dd>The final part is the message that will get sent. At the moment it will be put into the body as plain text. Please notice that you will have to quote or escape special characters in the message like white space.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/nagzillac/nagzillac.cfg</b></dt> 
<dd>The configuration file for the nagzilla client. Please see the comments in the file for informations on what to tweak.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The following sends a chat message to the rhonda user on the default server:</p>

<p>nagzillac &quot;chat^rhonda^hi there&quot;</p>
<p>This will send a message to a conference room on a different server:</p>

<p>nagzillac &quot;room^monitor@jabber.doma.in^alert - do something&quot;</p>
 <h2>SEE ALSO</h2>
<p><b>nagzillad</b>(1).</p> <h2>AUTHOR</h2>
<p>nagzillac was written by Bill Mathews.</p>
<p>This manual page was written by Rhonda D'Vine &lt;rhonda@debian.org&gt; for the Debian project (and may be used by others).</p>

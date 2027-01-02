---
title: "profanity-avatar(1)"
name: "profanity-avatar"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-avatar/"
description: "/avatar – the Profanity /avatar command."
---

<p>/avatar – the Profanity /avatar command.</p>
 <h2>DESCRIPTION</h2>
<p>Upload an avatar for yourself, disable your avatar, or download a contact's avatar (XEP-0084). If nothing happens after using this command, the user either doesn't have an avatar set or doesn't use XEP-0084 to publish it.</p>
 <h2>SYNOPSIS</h2>
<p>/avatar set &lt;path&gt;</p><p>/avatar disable</p><p>/avatar get &lt;barejid&gt;</p><p>/avatar open &lt;barejid&gt;</p><h2>ARGUMENTS</h2>
<p><b>set &lt;path&gt;</b></p>
<p>Set avatar to the image at &lt;path&gt;.</p>
<p><b>disable</b></p>
<p>Disable avatar publishing; your avatar will not display to others.</p>
<p><b>get &lt;barejid&gt;</b></p>
<p>Download the avatar. barejid is the JID to download avatar from.</p>
<p><b>open &lt;barejid&gt;</b></p>
<p>Download avatar and open it with command. See /executable.</p>
 <h2>EXAMPLES</h2>
<p>/avatar set ~/images/avatar.png</p>

<p>/avatar disable</p>

<p>/avatar get thor@valhalla.edda</p>

<p>/avatar open freyja@vanaheimr.edda</p>

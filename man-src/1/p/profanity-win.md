---
title: "profanity-win(1)"
name: "profanity-win"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-win/"
description: "/win – the Profanity /win command."
---

<p>/win – the Profanity /win command.</p>
 <h2>DESCRIPTION</h2>
<p>Move to the specified window.</p>
 <h2>SYNOPSIS</h2>
<p>/win console</p><p>/win &lt;num&gt;</p><p>/win &lt;barejid&gt;</p><p>/win &lt;nick&gt;</p><p>/win &lt;roomjid&gt;</p><p>/win &lt;roomoccupantjid&gt;</p><p>/win xmlconsole</p><p>/win &lt;plugin&gt;</p><h2>ARGUMENTS</h2>
<p><b>console</b></p>
<p>Focus the Console window.</p>
<p><b>&lt;num&gt;</b></p>
<p>Focus specified window number.</p>
<p><b>&lt;barejid&gt;</b></p>
<p>Focus chat window with contact by JID if open.</p>
<p><b>&lt;nick&gt;</b></p>
<p>Focus chat window with contact by nickname if open.</p>
<p><b>&lt;roomjid&gt;</b></p>
<p>Focus chat room window with roomjid if open.</p>
<p><b>&lt;roomoccupantjid&gt;</b></p>
<p>Focus private chat roomoccupantjid if open.</p>
<p><b>xmlconsole</b></p>
<p>Focus the XML Console window if open.</p>
<p><b>&lt;plugin&gt;</b></p>
<p>Focus the plugin window.</p>
 <h2>EXAMPLES</h2>
<p>/win console</p>

<p>/win 4</p>

<p>/win odin@valhalla.edda</p>

<p>/win Eddie</p>

<p>/win bigroom@conference.chat.org</p>

<p>/win bigroom@conference.chat.org/thor</p>

<p>/win wikipedia</p>

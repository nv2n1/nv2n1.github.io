---
title: "profanity-sub(1)"
name: "profanity-sub"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-sub/"
description: "/sub – the Profanity /sub command."
---

<p>/sub – the Profanity /sub command.</p>
 <h2>DESCRIPTION</h2>
<p>Manage subscriptions to contact presence. If jid is omitted, the contact of the current window is used.</p>
 <h2>SYNOPSIS</h2>
<p>/sub request [&lt;jid&gt;]</p><p>/sub allow [&lt;jid&gt;]</p><p>/sub deny [&lt;jid&gt;]</p><p>/sub show [&lt;jid&gt;]</p><p>/sub sent</p><p>/sub received</p><h2>ARGUMENTS</h2>
<p><b>request [&lt;jid&gt;]</b></p>
<p>Send a subscription request to the user.</p>
<p><b>allow [&lt;jid&gt;]</b></p>
<p>Approve a contact's subscription request.</p>
<p><b>deny [&lt;jid&gt;]</b></p>
<p>Remove subscription for a contact, or deny a request.</p>
<p><b>show [&lt;jid&gt;]</b></p>
<p>Show subscription status for a contact.</p>
<p><b>sent</b></p>
<p>Show all sent subscription requests pending a response.</p>
<p><b>received</b></p>
<p>Show all received subscription requests awaiting your response.</p>
 <h2>EXAMPLES</h2>
<p>/sub request odin@valhalla.edda</p>

<p>/sub allow odin@valhalla.edda</p>

<p>/sub request</p>

<p>/sub sent</p>

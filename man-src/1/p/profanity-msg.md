---
title: "profanity-msg(1)"
name: "profanity-msg"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-msg/"
description: "/msg – the Profanity /msg command."
---

<p>/msg – the Profanity /msg command.</p>
 <h2>DESCRIPTION</h2>
<p>Send a one to one chat message, or a private message to a chat room occupant. If the message is omitted, a new chat window will be opened without sending a message. Use quotes if the nickname includes spaces.</p>
 <h2>SYNOPSIS</h2>
<p>/msg &lt;contact&gt; [&lt;message&gt;]</p><p>/msg &lt;nick&gt; [&lt;message&gt;]</p><h2>ARGUMENTS</h2>
<p><b>&lt;contact&gt;</b></p>
<p>Open chat window with contact, by JID or nickname.</p>
<p><b>&lt;contact&gt; [&lt;message&gt;]</b></p>
<p>Send message to contact, by JID or nickname.</p>
<p><b>&lt;nick&gt;</b></p>
<p>Open private chat window with chat room occupant.</p>
<p><b>&lt;nick&gt; [&lt;message&gt;]</b></p>
<p>Send a private message to a chat room occupant.</p>
 <h2>EXAMPLES</h2>
<p>/msg thor@valhalla.edda Hey, here's a message!</p>

<p>/msg heimdall@valhalla.edda</p>

<p>/msg Thor Here is a private message</p>

<p>/msg &quot;My Friend&quot; Hi, how are you?</p>

---
title: "AuDispatchEvent(3)"
name: "audispatchevent"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audispatchevent/"
description: "AuDispatchEvent"
---

<h2><b>Name</b></h2>
<p><b>AuDispatchEvent</b> - send event to the event handlers.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuBool AuDispatchEvent(server, event)
AuServer *server;
AuEvent *event;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>event</i></dt> 
<dd>Specifies the event to be dispatched.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuDispatchEvent</b> sends <i>event</i> to the registered event handlers and returns <b>AuTrue</b> if any of the event handlers returned <b>AuTrue</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuRegisterEventHandler</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>

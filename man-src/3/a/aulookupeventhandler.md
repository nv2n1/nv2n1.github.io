---
title: "AuLookupEventHandler(3)"
name: "aulookupeventhandler"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aulookupeventhandler/"
description: "AuLookupEventHandler"
---

<h2><b>Name</b></h2>
<p><b>AuLookupEventHandler</b> - find the next handler for an event.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuEventHandlerRec *AuLookupEventHandler(server, event, start)
AuServer *server;
AuEvent *event;
AuEventHandlerRec *start;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>event</i></dt> 
<dd>Specifies the event to find a handler for.</dd> 
<dt><i>startwith</i></dt> 
<dd>Specifies the starting position.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuLookupEventHandler</b> searches the list of registered event handlers starting with <i>startwith</i>, and returns the next event handler or NULL if there isnt one.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuDispatchEvent</b>, <b>AuRegisterEventHandler</b>, <b>AuUnregisterEventHandler</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>

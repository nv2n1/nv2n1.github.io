---
title: "AuUnregisterEventHandler(3)"
name: "auunregistereventhandler"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auunregistereventhandler/"
description: "AuUnregisterEventHandler"
---

<h2><b>Name</b></h2>
<p><b>AuUnregisterEventHandler</b> - remove an event handler.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
void AuUnregisterEventHandler(server, handler)
AuServer *server;
AuEventHandlerRec *handler;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>handler</i></dt> 
<dd>Specifies the handler to unregister.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuUnregisterEventHandler</b> removes <i>handler</i> for use by <b>AuDispatchEvent</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuRegisterEventHandler</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>

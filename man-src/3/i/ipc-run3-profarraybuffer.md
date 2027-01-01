---
title: "IPC::Run3::ProfArrayBuffer(3)"
name: "ipc-run3-profarraybuffer"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-run3-profarraybuffer/"
description: "IPC::Run3::ProfArrayBuffer – Store profile events in RAM in an array"
---

<p>IPC::Run3::ProfArrayBuffer – Store profile events in RAM in an array</p>   <h2>METHODS</h2>
<dl> 
<dt>&quot;IPC::Run3::ProfArrayBuffer-&gt;new()&quot;</dt> 
 
<dt>&quot;$buffer-&gt;app_call(@events)&quot;</dt> 
 
<dt>&quot;$buffer-&gt;app_exit(@events)&quot;</dt> 
 
<dt>&quot;$buffer-&gt;run_exit(@events)&quot;</dt> 
<dd>The three above methods push the given events onto the stack of recorded events.</dd> 
<dt>get_events</dt> 
<dd>Returns a list of all the events. Each event is an ARRAY reference like:  <pre>   [ &quot;app_call&quot;, 1.1, ... ];
    </pre> </dd>
</dl>  <h2>COPYRIGHT</h2>
<p>Copyright 2003, R. Barrie Slaymaker, Jr., All Rights Reserved</p> <h2>LICENSE</h2>
<p>You may use this module under the terms of the BSD, Artistic, or GPL licenses, any version.</p> <h2>AUTHOR</h2>
<p>Barrie Slaymaker &lt;barries@slaysys.com&gt;</p>

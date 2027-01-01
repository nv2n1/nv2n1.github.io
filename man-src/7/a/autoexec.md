---
title: "AutoExec(7)"
name: "autoexec"
section: "7"
letter: "a"
url: "/docs/linux/man/7-autoexec/"
description: "AutoExec – functions to be executed by AfterStep on startup/shutdown"
---

<p><b>AutoExec</b> - functions to be executed by AfterStep on startup/shutdown</p>

 <h2>CONFIGURATION OPTIONS</h2>
<dl> 
<dt>Function <i>&quot;InitFunction&quot;</i> </dt> 
<dd> <p>gets exectued on startup.</p>  </dd> 
<dt>Function <i>&quot;RestartFunction&quot;</i> </dt> 
<dd> <p>gets executed on restart.</p> <p>See Also: AS Function for further details.</p>  <p>This is the file that initializes various Modules or programs when afterstep is either started or restarted. Each set is handled within Function stanzas.</p>    </dd>
</dl>

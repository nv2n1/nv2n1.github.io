---

title: "regsvr32-stable(1)"
name: "regsvr32-stable"
section: "1"
letter: "r"
url: "/docs/linux/man/1-regsvr32-stable/"
description: "regsvr32 – Wine DLL Registration Server"
---

<p>regsvr32 – Wine DLL Registration Server</p> <h2>SYNOPSIS</h2>
<pre><code>regsvr32 [/u] [/s] [/n] [/i[:cmdline]] dllname</code></pre><h2>DESCRIPTION</h2>
<p><b>regsvr32</b> is the Wine dll registration server, designed to be compatible with its Microsoft Windows counterpart. By default, it will register the given dll.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>/u</b></dt> 
<dd>Unregister the specified dll.</dd> 
<dt><b>/s</b></dt> 
<dd>Run regsvr32 silently (will not show any GUI dialogs).</dd> 
<dt><b>/i</b></dt> 
<dd>Call DllInstall passing it an optional <i>cmdline</i>. When used with <b>/u</b> calls DllUninstall.</dd> 
<dt><b>/n</b></dt> 
<dd>Do not call DllRegisterServer; this option must be used with <b>/i</b>.</dd>
</dl> <h2>BUGS</h2>
<p>Bugs can be reported on the <a href="https://bugs.winehq.org"><b>Wine bug tracker</b></a>.</p> <h2>AVAILABILITY</h2>
<p><b>regsvr32</b> is part of the Wine distribution, which is available through WineHQ, the <a href="https://www.winehq.org/"><b>Wine development headquarters</b></a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wine/">wine</a></b>(1), <br/> <a href="https://www.winehq.org/help"><b>Wine documentation and support</b></a>.</p>

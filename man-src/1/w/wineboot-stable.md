---

title: "wineboot-stable(1)"
name: "wineboot-stable"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wineboot-stable/"
description: "wineboot – perform Wine initialization, startup, and shutdown tasks"
---

<p>wineboot – perform Wine initialization, startup, and shutdown tasks</p> <h2>SYNOPSIS</h2>
<pre><code>wineboot [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>wineboot</b> performs the initial creation and setup of a WINEPREFIX for <a href="/docs/linux/man/1-wine/">wine</a>(1). It can also perform a simulated reboot or shutdown to any applications running within the WINEPREFIX.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Display help message.</dd> 
<dt><b>-e</b>,<b> --end-session</b></dt> 
<dd>End the current session cleanly.</dd> 
<dt><b>-f</b>,<b> --force</b></dt> 
<dd>Force exit for processes that don't exit cleanly</dd> 
<dt><b>-i</b>,<b> --init</b></dt> 
<dd>Initialize the WINEPREFIX.</dd> 
<dt><b>-k</b>,<b> --kill</b></dt> 
<dd>Kill running processes without any cleanup.</dd> 
<dt><b>-r</b>,<b> --restart</b></dt> 
<dd>Restart only, don't do normal startup operations.</dd> 
<dt><b>-s</b>,<b> --shutdown</b></dt> 
<dd>Shutdown only, don't reboot.</dd> 
<dt><b>-u</b>,<b> --update</b></dt> 
<dd>Update the WINEPREFIX.</dd>
</dl> <h2>BUGS</h2>
<p>Bugs can be reported on the <a href="https://bugs.winehq.org"><b>Wine bug tracker</b></a>.</p> <h2>AVAILABILITY</h2>
<p><b>wineboot</b> is part of the Wine distribution, which is available through WineHQ, the <a href="https://www.winehq.org/"><b>Wine development headquarters</b></a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wine/">wine</a></b>(1), <br/> <a href="https://www.winehq.org/help"><b>Wine documentation and support</b></a>.</p>

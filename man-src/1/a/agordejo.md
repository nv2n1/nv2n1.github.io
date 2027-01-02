---
title: "agordejo(1)"
name: "agordejo"
section: "1"
letter: "a"
url: "/docs/linux/man/1-agordejo/"
description: "Agordejo – Music and audio production session manager based on NSM."
---

<p>Agordejo – Music and audio production session manager based on NSM.</p> <h2>DESCRIPTION</h2>
<p>usage: agordejo [-h] [-v] [-V] [-u URL] [--nsm-url URL] [-l SESSION] [-c] [-i]</p>
<dl> 
 
<dd>[--session-root SESSIONROOT]</dd>
</dl>
<p>Agordejo - Version 0.4.2 - Copyright 2022 by Laborejo Software Suite - https://www.laborejo.org/agordejo</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>(Development) Switch the logger to INFO and print out all kinds of information to get a high-level idea of what the program is doing. You can also set the environment variable LSS_DEBUG=1</dd> 
<dt><b>-u</b> URL, <b>--url</b> URL</dt> 
<dd>Force URL for the session. If there is already a running session we will connect to it. Otherwise we will start one there. Default is local host with random port. Example: osc.udp://myhost.localdomain:14294/</dd> 
<dt><b>--nsm-url</b> URL</dt> 
<dd>Same as <b>--url</b>.</dd> 
<dt><b>-l</b> SESSION, <b>--load-session</b> SESSION</dt> 
<dd>Session to open on startup, must exist. Overrides <b>--continue</b></dd> 
<dt><b>-c</b>, <b>--continue</b></dt> 
<dd>Autostart last active session.</dd> 
<dt><b>-i</b>, <b>--hide</b></dt> 
<dd>Start GUI hidden in tray, only if tray available on system.</dd> 
<dt><b>--session-root</b> SESSIONROOT</dt> 
<dd>Root directory of all sessions. Defaults to $XDG_DATA_HOME/nsm/</dd>
</dl> <h2>USAGE</h2>
<p>Agordejo (Esperanto: 'place to set things up') is a music production session manager. It is used to start your programs, remember their (JACK) interconnections and make your life easier in general.</p>

<p>You can create a session, or project, add programs to it and then use commands to save, start/stop, hide/show all programs at once, or individually. At a later date you can then re-open the session and continue where you left off.</p>

<p>Agordejo does not re-invent the wheel but instead uses the New-Session-Manager daemon and enhances it with some tricks of its own, that always remain 100% compatible with the original sessions.</p> <h2>EXAMPLES</h2>
<p>Run agordejo. You are now in the session overview. Press the &quot;Quick New&quot; button and add programs by a double clicking on the list. Try right-clicking on many things to get more options in context menus.</p> <h2>REPORTING BUGS</h2>
<p>https://www.laborejo.org/bugs</p> <h2>COPYRIGHT</h2>
<p>Agordejo 0.4.2 - Copyright 2022 Laborejo Software Suite https://www.laborejo.org/</p> <h2>SEE ALSO</h2>
<p>The full documentation for Agordejo is maintained as a multi-lingual html site to your systems doc-dir. For example: <br/> xdg-open file:///usr/share/doc/agordejo/index.html</p>
<p>The documentation can also be found online https://www.laborejo.org/documentation/agordejo</p>

---

title: "gajim(1)"
name: "gajim"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gajim/"
description: "gajim – a fully-featured XMPP chat client"
---

<p>gajim – a fully-featured XMPP chat client</p> <h2>SYNOPSIS</h2>
<p>gajim -h</p><p>gajim --start-chat</p><p>gajim [-V] [-q] [-v] [-w] [-l subsystem=level] [-u name] [-c directory] [--configure path] [--export-settings path] [--gdebug] [--cprofile]</p><h2>DESCRIPTION</h2>
<p><b>gajim</b> aims to be an easy to use and fully-featured XMPP client. Just chat with your friends or family, easily share pictures and thoughts or discuss the news with your groups. Chat securely with End-to-End encryption via OMEMO or OpenPGP. gajim integrates well with your other devices: simply continue conversations on your mobile device.</p>
<p>XMPP is the Extensible Messaging and Presence Protocol, a set of open technologies for instant messaging, presence, multi-party chat, voice and video calls, collaboration, lightweight middle‐ ware, content syndication, and generalized routing of XML data. For more information on the XMPP protocol see https://xmpp.org/about/.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Show help options</dd> 
<dt>-V, --version</dt> 
<dd>Show the application’s version</dd> 
<dt>-q, --quiet</dt> 
<dd>Show only critical errors</dd> 
<dt>-v, --verbose</dt> 
<dd>Print XML stanzas and other debug information</dd> 
<dt>-w, --warnings</dt> 
<dd>Show all warnings</dd> 
<dt>-l, --loglevel=SUBSYSTEM=LEVEL</dt> 
<dd>Configure logging</dd>
</dl> <p>SUBSYSTEM e.g. gajim.c.m</p>
<p>LEVEL (DEBUG, INFO, WARNING, ERROR, CRITICAL)</p>
<p>Example: gajim.c.m=DEBUG</p> <dl> 
<dt>-u, --user-profile=NAME</dt> 
<dd>Use a profile to run multiple Gajim instances</dd> 
<dt>-c, --config-path=PATH</dt> 
<dd>Set configuration directory</dd> 
<dt>--configure=PATH</dt> 
<dd>Configure Gajim with values from a .json file</dd> 
<dt>--export-settings=PATH</dt> 
<dd>Export settings to a .json file</dd> 
<dt>--gdebug</dt> 
<dd>Sets an environment variable so GLib debug messages are printed</dd> 
<dt>--cprofile</dt> 
<dd>Profile application with cprofile</dd> 
<dt>--start-chat</dt> 
<dd>Start a new chat</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$XDG_CACHE_HOME/gajim/</dt> 
<dd>The directory for cached data.</dd> 
<dt>$XDG_CONFIG_HOME/gajim/</dt> 
<dd>The directory where settings and configurations are stored.</dd> 
<dt>$XDG_DATA_HOME/gajim/</dt> 
<dd>The directory where all persistent data, e.g. the message database, is stored.</dd>
</dl> <h2>BUGS</h2>
<p>Please submit bugs at https://dev.gajim.org/gajim/gajim/issues.</p> <h2>SUPPORT</h2>
<p>You are welcome to join us at xmpp:gajim@conference.gajim.org?join.</p> <h2>COPYRIGHT</h2>
<p>gajim is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 3 only.</p>
<p>gajim is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHORS</h2>
<p>Philipp Hörist, Daniel Brötzmann, Yann Leboulanger.</p>

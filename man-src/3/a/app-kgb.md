---
title: "App::KGB(3)"
name: "app-kgb"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-kgb/"
description: "App::KGB – collaborative IRC helper"
---

<p>App::KGB – collaborative IRC helper</p> <h2>DESCRIPTION</h2>
<p><b>App::KGB</b> is a helper aimed at people working together using version control systems and IRC. It has two parts:</p>
<dl> 
<dt>server, <b><a href="/docs/linux/man/1-kgb-bot/">kgb-bot</a></b>(1)</dt> 
<dd>A daemon listening for commit notifications that relays them to IRC.</dd> 
<dt>client, <b><a href="/docs/linux/man/1-kgb-client/">kgb-client</a></b>(1), App::KGB::Client</dt> 
<dd>Hooks into the version control system and sends commit notifications to the daemon.</dd>
</dl> <h3>SUPPORTED VERSION CONTROL SYSTEMS</h3>
<dl> 
<dt>Git</dt> 
 
<dt>Subversion</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-kgb-client/">kgb-client</a></b>(1)</dt> 
 
<dt>App::KGB::Client</dt> 
 
<dt><b><a href="/docs/linux/man/1-kgb-bot/">kgb-bot</a></b>(1)</dt> 

</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Martina Ferrari tina@debian.org</dt> 
 
<dt>Damyan Ivanov dmn@debian.org</dt> 

</dl> <h2>LICENSE</h2>
<p>Copyright (C) 2008 Martina Ferrari Copyright (C) 2008-2009, 2025 Damyan Ivanov Copyright (C) 2023 Antoine Beaupré</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>

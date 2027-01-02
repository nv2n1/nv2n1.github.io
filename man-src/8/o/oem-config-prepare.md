---
title: "oem-config-prepare(8)"
name: "oem-config-prepare"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oem-config-prepare/"
description: "oem-config-prepare – prepare system for shipping to end user"
---

<p><code>oem-config-prepare</code> – prepare system for shipping to end user</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>oem-config-prepare</code></td> <td>[<code>--quiet</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>oem-config-prepare</code> arranges for oem-config-firstboot(8) to be run the next time the system boots. It removes some machine-specific files such as persistent udev rules and <a href="/docs/linux/man/1-ssh/">ssh</a>(1) known_hosts files that should not be duplicated to cloned machines.</p>
<p>The following options are available:</p>
<dl> 
<dt><code>--quiet</code></dt> 
<dd>Do not display a confirmation message.</dd>
</dl> <h2>AUTHOR</h2>
<p>Colin Watson ⟨cjwatson@ubuntu.com⟩</p>
<p><code>oem-config</code> is copyright © 2005, 2006, 2007, 2008 Canonical Ltd., and copyright © 2006, 2007 Anirudh Ramesh. See the GNU General Public License version 2 or later for copying conditions. A copy of the GNU General Public License is available in /usr/share/common-licenses/GPL.</p>

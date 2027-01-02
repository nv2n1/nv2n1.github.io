---
title: "oem-config-firstboot(8)"
name: "oem-config-firstboot"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oem-config-firstboot/"
description: "oem-config-firstboot – run oem-config on first boot after shipping to end user"
---

<p><code>oem-config-firstboot</code> – run oem-config on first boot after shipping to end user</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>oem-config-firstboot</code></td> <td>[<code>--debug</code>] [<code>--automatic</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>oem-config-firstboot</code> performs some minor set-up before calling oem-config(8) (possibly via oem-config-dm(8)) to ask configuration questions of the end user. It will call oem-config(8) up to five times until it succeeds (exiting zero). If it succeeds, it will clean up the temporary OEM configuration user created during initial installation, and arrange for <code>oem-config-firstboot</code> not to be run again. If it fails every time, it will drop to a shell to help the end user fix things up.</p>
<p><code>oem-config-firstboot</code> is suitable for calling from an init script, and is not intended to be run directly by users.</p>
<p>The following options are available:</p>
<dl> 
<dt><code>-d</code>, <code>--debug</code></dt> 
<dd>Run in debugging mode, sending verbose information to /var/log/oem-config.log that may be useful to developers. <i>Note that passwords will be logged in debugging mode!</i> <p>In debugging mode, <code>oem-config-firstboot</code> will only try to run oem-config(8) once, and will not provide a panic shell on failure.</p> </dd> 
<dt><code>--automatic</code></dt> 
<dd>Run in automatic mode, read a preseed file, quietly apply all preseeded values and do not ask any questions for already preseeded answers. If the option <code>automatic-oem-config</code> is set on the kernel command line at boot time, this option is used automatically.</dd>
</dl> <h2>AUTHOR</h2>
<p>Colin Watson ⟨cjwatson@ubuntu.com⟩</p>
<p><code>oem-config</code> is copyright © 2005, 2006, 2007, 2008 Canonical Ltd., and copyright © 2006, 2007 Anirudh Ramesh. See the GNU General Public License version 2 or later for copying conditions. A copy of the GNU General Public License is available in /usr/share/common-licenses/GPL.</p>

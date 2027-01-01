---
title: "kacpimon(8)"
name: "kacpimon"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kacpimon/"
description: "kacpimon – Kernel ACPI Event Monitor"
---

<p>kacpimon – Kernel ACPI Event Monitor</p> <h2>SYNOPSIS</h2>
<pre><code>kacpimon</code></pre><h2>DESCRIPTION</h2>
<p><b>kacpimon</b> is a monitor program that connects to three sources of ACPI events:</p>
<dl> 
 
<dd>1. /proc/acpi/event <br/> 2. netlink <br/> 3. the input layer (/dev/input/event*)</dd>
</dl>
<p><b>kacpimon</b> then reports on what it sees while it is connected.</p>
<p>Use <b>kacpimon</b> to make sure your kernel is sending acpi-related events via the three sources mentioned above.</p>
<p>Since both <b><a href="/docs/linux/man/8-acpid/">acpid</a></b>(8) and <b>kacpimon</b> connect to the same sources, be sure to stop <b><a href="/docs/linux/man/8-acpid/">acpid</a></b>(8) before running kacpimon. If you are using <b>upstart</b>(7), use <b><a href="/docs/linux/man/8-initctl/">initctl</a></b>(8) to stop <b><a href="/docs/linux/man/8-acpid/">acpid</a></b>(8). If you are using <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), use <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1) to stop <b><a href="/docs/linux/man/8-acpid/">acpid</a></b>(8). If you aren't using either of those, you can try <b><a href="/docs/linux/man/1-killall/">killall</a></b>(1) to stop <b><a href="/docs/linux/man/8-acpid/">acpid</a></b>(8).</p>
<p>Be sure to run <b>kacpimon</b> as root or else it won't be able to open /proc/acpi/event or the input layer:</p>
<dl> 
 
<dd>sudo kacpimon</dd>
</dl>
<p>If you want to pipe the output of <b>kacpimon</b> to a file, be sure to use the &quot;Esc&quot; key to exit rather than Ctrl-C. Using Ctrl-C will cause output to be lost.</p> <h2>FILES</h2>
<dl> 
<dt><i>/proc/acpi/event</i></dt> 
<dd>kernel ACPI event file</dd> 
<dt><i>/dev/input/event*</i></dt> 
<dd>input layer event files</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-acpi_listen/">acpi_listen</a></b>(8), <b><a href="/docs/linux/man/8-acpid/">acpid</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Ted Felix &lt;www.tedfelix.com&gt;</p> <h2>TODO</h2>
<p>- Make kacpimon something that actually gets installed?</p> <h2>LICENSE</h2>
<p>kacpimon - Kernel ACPI Event Monitor <br/> Copyright (C) 2009-2013 Ted Felix (www.tedfelix.com)</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA Or visit www.gnu.org.</p>

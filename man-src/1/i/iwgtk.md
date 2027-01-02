---
title: "iwgtk(1)"
name: "iwgtk"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iwgtk/"
description: "iwgtk – Wireless network management GUI"
---

<p>iwgtk – Wireless network management GUI</p> <h2>SYNOPSIS</h2>
<pre><code>iwgtk [options]</code></pre><h2>OPTIONS</h2>
<p><b>-i, --indicators</b></p>
<p>Launch indicator daemon</p>
<p><b>-n, --notifications</b></p>
<p>Enable desktop notifications (default)</p>
<p><b>-N, --no-notifications</b></p>
<p>Disable desktop notifications</p>
<p><b>-h, --help</b></p>
<p>Show command line options and quit</p>
<p><b>-V, --version</b></p>
<p>Print version number and quit</p> <h2>DESCRIPTION</h2>
<p>iwgtk is a graphical utility for managing wireless network connections via iwd. Supported functionality is similar to that of iwctl.</p> <h2>CONFIGURATION</h2>
<p>Icon colors and other options can be customized by editing the application's configuration file. The system-wide configuration file is located at <b>/etc/iwgtk.conf</b>. This file can be copied to <b>~/.config/iwgtk.conf</b> if desired, in which case the system-wide configuration file will be ignored. For further instructions, please see <i>iwgtk</i>(5) and refer to the comments in <b>iwgtk.conf</b>.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs using the issue tracker on Github &lt;https://github.com/J-Lentz/iwgtk/issues&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2023 Jesse Lentz &lt;jesse@twosheds.org&gt; and contributors</p>
<p>iwgtk is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>iwgtk is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with iwgtk. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><i>iwgtk</i>(5)</p>

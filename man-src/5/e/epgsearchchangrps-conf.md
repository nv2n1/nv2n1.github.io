---
title: "epgsearchchangrps.conf(5)"
name: "epgsearchchangrps-conf"
section: "5"
letter: "e"
url: "/docs/linux/man/5-epgsearchchangrps-conf/"
description: "epgsearchchangrps.conf – channel groups"
---

<p>epgsearchchangrps.conf – channel groups</p> <h2>DESCRIPTION</h2>
<p>In EPGSearch, channels can form channel groups, which can be used in searches and search timers. This allows the central management of channels to be scanned for multiple searches and search timers.</p>
<p>The channel groups are saved in this file.</p> <h2>SYNTAX</h2>
<p>Each line defines a channel group and starts with the group name, followed by the list of channels it comprises. A '|' character serves as field separator.</p> <h2>EXAMPLE</h2>
<pre>    Private broadcasting|S19.2E-133-33-46|S19.2E-133-33-51
    Pro7 primary|S19.2E-133-33-46|S19.2E-133-33-47
    RTL primary|S19.2E-1-1089-12003|S19.2E-1-1089-12090
</pre> <h2>AUTHORS (man pages)</h2>
<p>Originally provided by Mike Constabel &lt;epgsearch (at) constabel (dot) net&gt;.</p>
<p>Revised and adapted to recent plugin features by the current maintainers.</p> <h2>PROJECT SITE</h2>
<p>The plugin is maintained as GitHub project:</p>
<p>&lt;https://github.com/vdr-projects/vdr-plugin-epgsearch/&gt;</p> <h2>REPORTING BUGS</h2>
<p>Issues can be reported, and features be suggested, through the project's bug tracker:</p>
<p>&lt;https://github.com/vdr-projects/vdr-plugin-epgsearch/issues/&gt;</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (C) 2004-2010 Christian Wieninger</p>
<p>Copyright © 2011-2025 TomJoad (VDR-Portal), et al.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA Or, point your browser to &lt;https://www.gnu.org/licenses/old-licenses/gpl-2.0.html&gt;</p>
<p>The original author can be reached via cwieninger@gmx.de.</p>
<p>Current maintainers can be reached via the project's GitHub site (see above).</p>
<p>The MD5 code has been derived from the MD5 Message-Digest Algorithm of RSA Data Security, Inc.</p> <h2>SEE ALSO</h2>
<p><b>epgsearch</b>(1), <b>epgsearch</b>(4), <b>epgsearch.conf</b>(5)</p>

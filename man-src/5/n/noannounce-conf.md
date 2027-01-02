---
title: "noannounce.conf(5)"
name: "noannounce-conf"
section: "5"
letter: "n"
url: "/docs/linux/man/5-noannounce-conf/"
description: "noannounce.conf – events not to be announced by OSD"
---

<p>noannounce.conf – events not to be announced by OSD</p> <h2>DESCRIPTION</h2>
<p>This file contains a events not to be announced by OSD when found by the search-timer background thread.</p>
<p>If you press one of the keys 'OK' or 0 to 9 during an event announcement, you will be asked whether you want to disable future announcements permanently (keys 'OK' or 0) or just for the next 1 to 9 days (corresponding to the keys 1 to 9). If you confirm by pressing the key 'OK' again, the setting will be applied.</p> <h2>FORMAT</h2>
<p>Every line represents an event not to be announced, comprising the following fields:</p>
<dl> 
<dt><b>1 – Title</b></dt> 
<dd>String with the event's title.</dd> 
<dt><b>2 – Subtitle (&quot;episode&quot;)</b></dt> 
<dd>String with the event's subtitle, which often refers to the episode of a series.</dd> 
<dt><b>3 – Channel identifier</b></dt> 
<dd>String with the event's channel identifier in VDR notation (e.g., 'S19.2E-1-1019-10301').</dd> 
<dt><b>4 – Start time</b></dt> 
<dd>The event's start date and time in <i>Epoch</i> encoding (i.e., seconds since 1970-01-01 00:00 UTC).</dd> 
<dt><b>5 – Time of next announcement</b></dt> 
<dd>The date and time of the event's next announcement in <i>Epoch</i> encoding (i.e., seconds since 1970-01-01 00:00 UTC). <p>A value of 0 permanently disables future announcements.</p> </dd>
</dl>
<p>Fields are separated by ':' characters. Thus, a ':' character in title or subtitle will be translated to a '|' character.</p> <h2>AUTHORS (man pages)</h2>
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
<p><b>epgsearch</b>(1)</p>

---
title: "timersdone.conf(5)"
name: "timersdone-conf"
section: "5"
letter: "t"
url: "/docs/linux/man/5-timersdone-conf/"
description: "timersdone.conf – pending timers created by search timers"
---

<p>timersdone.conf – pending timers created by search timers</p> <h2>DESCRIPTION</h2>
<p>This file contains pending timers that have been created by search timers. If the setup option 'Recreate timers after deletion' is set to 'no', EPGSearch uses this list to check whether a timer has already been created and, if so, does not create the timer again. As soon as the associated recording has taken place, the timer is automatically removed from this list.</p> <h2>FORMAT</h2>
<p>Every line represents a pending timer, comprising the following fields:</p>
<dl> 
<dt><b>1 – Channel identifier</b></dt> 
<dd>String with the timer's channel identifier in VDR notation (e.g., 'S19.2E-1-1019-10301').</dd> 
<dt><b>2 – Start time</b></dt> 
<dd>The timer's start date and time in <i>Epoch</i> encoding (i.e., seconds since 1970-01-01 00:00 UTC).</dd> 
<dt><b>3 – Stop time</b></dt> 
<dd>The timer's stop date and time in <i>Epoch</i> encoding (i.e., seconds since 1970-01-01 00:00 UTC).</dd> 
<dt><b>4 – Search-timer identifier</b></dt> 
<dd>Integer with the unique identifier of the search timer that has created the timer.</dd> 
<dt><b>5 – Title</b></dt> 
<dd>String with the event's title.</dd> 
<dt><b>6 – Subtitle</b></dt> 
<dd>String with the event's subtitle.</dd> 
<dt><b>7 – Details</b></dt> 
<dd>String containing the date and start time of the timer, as well as the name (or alternatively, the number) of the channel.</dd>
</dl>
<p>Fields are separated by ':' characters. Thus, a ':' character in title, subtitle, or details will be translated to a '|' character.</p> <h2>EXAMPLE</h2>
<pre>    S19.2E-1-1011-11130:1757678880:1757682000:47:The Rookie:The Checklist:Fr. 12.09. 14|08 - zdf_neo HD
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
<p><b>epgsearch</b>(1)</p>

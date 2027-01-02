---
title: "epgsearchswitchtimers.conf(5)"
name: "epgsearchswitchtimers-conf"
section: "5"
letter: "e"
url: "/docs/linux/man/5-epgsearchswitchtimers-conf/"
description: "epgsearchswitchtimer.conf – switch timers"
---

<p>epgsearchswitchtimer.conf – switch timers</p> <h2>DESCRIPTION</h2>
<p>Switch timers can be created in EPGSearch via the menu 'Schedules' or by means of search timers. They can switch the channel at the beginning of an event or just inform about an event's start by OSD.</p>
<p>The switch timers are saved in this file.</p> <h2>SYNTAX</h2>
<p>Every line represents a switch timer, comprising the following fields:</p>
<dl> 
<dt><b>1 – Channel identifier</b></dt> 
<dd>String with the channel identifier in VDR notation (e.g., 'S19.2E-1-1019-10301').</dd> 
<dt><b>2 – Event identifier</b></dt> 
<dd>Integer with the VDR's unique event identifier.</dd> 
<dt><b>3 – Start time</b></dt> 
<dd>The event's start date and time in <i>Epoch</i> encoding (i.e., seconds since 1970-01-01 00:00 UTC).</dd> 
<dt><b>5 – Margin at start [minutes]</b></dt> 
<dd>Integer with a positive value.</dd> 
<dt><b>5 – Action</b></dt> 
<dd>Enumeration with the following values:</dd>
</dl> <dl> 
<dt>0 = switch only</dt> 
 
<dt>1 = announce by OSD</dt> 
 
<dt>2 = announce by OSD and switch</dt> 

</dl> 
 <dl> 
<dt><b>6 – Unmute sound</b></dt> 
<dd>Flag with values 0 = no, 1 = yes.</dd>
</dl>
<p>The fields of a switch timer are separated by ':' characters.</p> <h2>EXAMPLE</h2>
<pre>    S19.2E-1-1089-12060:52221:1153322700:1:2:1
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
<p><b>epgsearch</b>(1), <b>epgsearch</b>(4)</p>

---
title: "epgsearchdirs.conf(5)"
name: "epgsearchdirs-conf"
section: "5"
letter: "e"
url: "/docs/linux/man/5-epgsearchdirs-conf/"
description: "epgsearchdirs.conf – recording directories"
---

<p>epgsearchdirs.conf – recording directories</p> <h2>DESCRIPTION</h2>
<p>In EPGSearch, you often have to enter entire directory paths, for example, when editing search timers. Since this is rather tedious, frequently used paths can be specified in this file, which can then be easily selected from the menu.</p>
<p>This file is one of the sources for the 'Select directory' menu. The items displayed are collected from the following sources:</p>
<ul> <li>current recording directories</li> <li>current timer directories</li> <li>directories used in search timers</li> <li>directories specified in this file</li> <li>entries in the VDR file <i>folders.conf</i></li>
</ul>
<p>The menu consolidates the found directories and displays only distinct ones. The key 'yellow' allows changing the level of the directories shown. Items containing EPG category variables, like '%Genre%', always appear before other directories. They also do not depend on the level and are shown with their full directory path.</p>
<p>If this menu is called from the timer-edit menu and the selected item already contains the variables '%Title%' or %Subtitle, the timer's 'File' entry gets cleared, since title or subtitle already included in the 'Directory' item.</p> <h2>SYNTAX</h2>
<p>Each line contains the pathname of a directory that can include variables, if necessary. You can use internal variables, those of EPG categories configured in <i>epgsearchcats.conf</i>, and variables defined in <i>epgsearchuservars.conf</i>.</p>
<p>The following internal variables are available:</p>
<dl> 
<dt><b>%Time</b><b>%</b></dt> 
<dd>An event's start time in 'HH:MM' format.</dd> 
<dt><b>%Time_D</b><b>%</b></dt> 
<dd>An event's start date in 'DD' format.</dd> 
<dt><b>%Time_W</b><b>%</b></dt> 
<dd>Name of the weekday on which an event starts.</dd> 
<dt><b>%Time_Lng</b><b>%</b></dt> 
<dd>An event's start date and time in <i>Epoch</i> encoding (i.e., seconds since 1970-01-01 00:00 UTC).</dd> 
<dt><b>%Date</b><b>%</b></dt> 
<dd>An event's start date in 'DD.MM.YY' format.</dd> 
<dt><b>%DateSh</b><b>%</b></dt> 
<dd>An event's start date in 'DD.MM' format.</dd> 
<dt><b>%Title</b><b>%</b></dt> 
<dd>An event's title.</dd> 
<dt><b>%Subtitle</b><b>%</b></dt> 
<dd>An event's subtitle.</dd>
</dl>
<p>Also see <b>epgsearchcats.conf</b>(5) and <b>epgsearchuservars.conf</b>(5) for further variables.</p> <h2>EXAMPLE</h2>
<pre>   %Category%~%Genre%
   %Category%~%Genre%~%Title%~%Episode%: %Subtitle%
   %Series%
   Information~Nature~%Title%~%Episode%: %Subtitle%
   Movies~Action
   Movies~Documentary
   Movies~Drama
   Movies~Horror
   Music
   Sports
</pre> <h2>AUTHOR (man pages)</h2>
<p>Mike Constabel &lt;epgsearch (at) constabel (dot) net&gt;</p> <h2>REPORT BUGS</h2>
<p>Bug reports (german):</p>
<p>&lt;http://projects.vdr-developer.org/projects/plg-epgsearch&gt;</p>
<p>Mailing list:</p>
<p>&lt;http://www.vdr-developer.org/mailman/listinfo/epgsearch&gt;</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (C) 2004-2010 Christian Wieninger</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA Or, point your browser to http://www.gnu.org/licenses/old-licenses/gpl-2.0.html</p>
<p>The author can be reached at cwieninger@gmx.de</p>
<p>The project's page is at http://winni.vdr-developer.org/epgsearch</p>
<p>The MD5 code has been derived from the MD5 Message-Digest Algorithm of RSA Data Security, Inc.</p> <h2>SEE ALSO</h2>
<p><b>epgsearch</b>(1), <b>epgsearchcats.conf</b>(5), <b>epgsearchuservars.conf</b>(5)</p>

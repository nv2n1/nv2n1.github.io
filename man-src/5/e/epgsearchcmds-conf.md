---
title: "epgsearchcmds.conf(5)"
name: "epgsearchcmds-conf"
section: "5"
letter: "e"
url: "/docs/linux/man/5-epgsearchcmds-conf/"
description: "epgsearchcmds.conf – EPG commands"
---

<p>epgsearchcmds.conf – EPG commands</p> <h2>DESCRIPTION</h2>
<p>This file contains commands that – like for the VDR's <i>commands.conf</i> or <i>reccmds.conf</i> – can be applied to the selected event in one of the EPG menus. However, nested commands, as introduced by VDR 1.7.12, are not supported.</p>
<p>EPGSearch has eight preset commands. If a file <i>epgsearchcmds.conf</i> exists, its commands will be appended to the list of the internal commands and start at position 9.</p> <h3>Localization</h3>
<p>If you like to have a language-dependent list of commands, simply translate your present <i>epgsearchcmds.conf</i> to your preferred OSD language and store it with the filename <i>epgsearchcmds-&lt;LOC&gt;.conf</i>, where <i>&lt;LOC&gt;</i> is the locale's code from <i>i18n.c</i>:</p>

<pre>    { &quot;eng,dos&quot;,
      &quot;deu,ger&quot;,
      &quot;slv&quot;,
      &quot;ita&quot;,
      &quot;dut,nla,nld&quot;,
      &quot;por&quot;,
      &quot;fra,fre&quot;,
      &quot;nor&quot;,
      &quot;fin,smi&quot;,
      &quot;pol&quot;,
      &quot;esl,spa&quot;,
      &quot;ell,gre&quot;,
      &quot;sve,swe&quot;,
      &quot;rom,rum&quot;,
      &quot;hun&quot;,
      &quot;cat,cln&quot;,
      &quot;rus&quot;,
      &quot;hrv&quot;,
      &quot;est&quot;,
      &quot;dan&quot;
      // see the source file
      // for the complete list
    }
</pre>
<p>If more codes are listed for a language (e.g., 'eng,dos'), choose one of them.</p>
<p>If a file corresponding to the VDR's OSD language is available, it will be loaded. If no such file exists, the system will attempt to load the <i>epgsearchcmds.conf</i> file instead.</p> <h3>Command parameters</h3>
<p>When a command is executed, the following parameters will be provided:</p>
<dl> 
<dt><b>$1</b><b></b></dt> 
<dd>Title of the EPG entry.</dd> 
<dt><b>$2</b><b></b></dt> 
<dd>Start time of the EPG entry in <i>Epoch</i> encoding (i.e., seconds since 1970-01-01 00:00 UTC), like in the shutdown script.</dd> 
<dt><b>$3</b><b></b></dt> 
<dd>Stop time of the EPG entry in <i>Epoch</i> encoding (i.e., seconds since 1970-01-01 00:00 UTC).</dd> 
<dt><b>$4</b><b></b></dt> 
<dd>Channel number of the EPG entry.</dd> 
<dt><b>$5</b><b></b></dt> 
<dd>Long channel name of the EPG entry.</dd> 
<dt><b>$6</b><b></b></dt> 
<dd>Subtitle of the EPG entry, or an empty string if not present.</dd>
</dl>
<p>Strings are enclosed in single quotes (apostrophes) when the command is called.</p> <h2>SYNTAX</h2>
<p>Every line within the file represents a user-defined command, comprising the following fields:</p>
<dl> 
<dt><b>Menu entry</b></dt> 
<dd>Term under which the command shall appear in the command list. The term must not contain ':' characters. If the term ends with a '?' character, confirmation will be requested before the command is executed.</dd> 
<dt><b>Command</b></dt> 
<dd>Program or script to be executed when the command is invoked. The use of full pathnames is recommended.</dd>
</dl>
<p>The fields are separated by a ':' character. if contained in the command's invocation, a ':' character does not need to be treated specially, that is, be replaced with a specific substitute.</p>
<p>Lines beginning with a '#' character represent comments and are ignored.</p> <h2>EXAMPLES</h2>
<pre> Remember event?               : /usr/local/bin/rememberevent.sh 0
 Remember and switch to event? : /usr/local/bin/rememberevent.sh 1
 Show EPG                      : /usr/local/bin/epg2taste.sh
</pre>
<p>The above scripts, amongst others, can be found in the directory <i>scripts</i> of the EPGSearch sources.</p> <h2>AUTHORS (man pages)</h2>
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

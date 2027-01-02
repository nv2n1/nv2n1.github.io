---
title: "lcm-logplayer-gui(1)"
name: "lcm-logplayer-gui"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lcm-logplayer-gui/"
description: "lcm-logplayer-gui – full featured log playback and editing tool"
---

<p>lcm-logplayer-gui – full featured log playback and editing tool</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>lcm-logplayer-gui </b><i>[options]</i> <i>[FILE]</i></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>lcm-logplayer-gui</b> is the Lightweight Communications and Marshalling log playback tool. It provides a graphical user interface for playing logfiles recorded with lcm-logger. Features include random access, different playback speeds, channel suppression and remapping, and more.</p>
<p><b>lcm-logplayer-gui</b> is written in Java, and uses the LCM Java bindings. Consequently, running it requires a working Java virtual machine.</p>
 <h2>OPTIONS</h2>
<p>The following options are provided by <b>lcm-logplayer-gui</b></p>
<dl> 
<dt><b>-l, --lcm-url=<i>URL</i></b></dt> 
<dd>Use the specified LCM URL</dd> 
<dt><b>-t, --title [LABEL]</b></dt> 
<dd>Display LABEL in the window title</dd> 
<dt><b>--title-url</b></dt> 
<dd>Display the LCM URL in the title</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Shows some help text and exits  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lcm-logger</b>(1) <b>lcm-logplayer</b>(1)</p>
 <h2>COPYRIGHT</h2>
<p>lcm-logplayer-gui is part of the Lightweight Communications and Marshalling (LCM) project. Permission is granted to copy, distribute and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version. See the file COPYING in the LCM distribution for more details regarding distribution.</p>
<p>LCM is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details. You should have received a copy of the GNU Lesser General Public License along with LCM; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Albert Huang.</p>

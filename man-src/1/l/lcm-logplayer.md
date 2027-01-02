---
title: "lcm-logplayer(1)"
name: "lcm-logplayer"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lcm-logplayer/"
description: "lcm-logplayer – minimalist log playback tool"
---

<p>lcm-logplayer – minimalist log playback tool</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>lcm-logplayer </b><i>[options]</i> <i>[FILE]</i></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>lcm-logplayer</b> is a minimalist Lightweight Communications and Marshalling logfile playback tool. It provides a small set of options for controlling logfile playback, and is primarily intended for situations where a command line program is either desired or the only option. In situations where both Java and a graphical interface are available, <b>lcm-logplayer-gui</b> provides a more featureful logplayer with a graphical user interface.</p>
 <h2>OPTIONS</h2>
<p>The following options are provided by <b>lcm-logplayer</b></p>
<dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Print information about each packet.</dd> 
<dt><b>-s, --speed=<i>NUM</i></b></dt> 
<dd>Playback speed multiplier. Default is 1.0</dd> 
<dt><b>-e, --regexp=<i>EXPR</i></b></dt> 
<dd>POSIX regular expression of channels to play.</dd> 
<dt><b>-l, --lcm-url=<i>URL</i></b></dt> 
<dd>Play logged messages on the specified LCM URL.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Shows some help text and exits  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lcm-logplayer-gui</b>(1) <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7)</p>
 <h2>COPYRIGHT</h2>
<p>lcm-logplayer is part of the Lightweight Communications and Marshalling (LCM) project. Permission is granted to copy, distribute and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version. See the file COPYING in the LCM distribution for more details regarding distribution.</p>
<p>LCM is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details. You should have received a copy of the GNU Lesser General Public License along with LCM; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Albert Huang.</p>

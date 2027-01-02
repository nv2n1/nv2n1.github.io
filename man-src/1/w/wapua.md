---
title: "wApua(1)"
name: "wapua"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wapua/"
description: "wApua – web browser for WAP WML pages"
---

<p>wApua – web browser for WAP WML pages</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>wApua [-f <i>configfile</i>] [-d <i>debuglevel</i>] [<i>starturl</i>]</dt> 
 
<dt>wApua (-h|--help|--usage)</dt> 

</dl><h2>DESCRIPTION</h2>
<p>wApua is a browser for WAP (Wireless Application Protocol) pages written in the Wireless Markup Language (WML). It supports WML 1.1 and 1.2 except forms.</p>
<p>It is written in Perl and uses the Perl/Tk library for its GUI and libwww-perl for the network parts. So it supports all transport protocols, libwww-perl (LWP) supports.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help, --usage</dt> 
<dd>Shows a summary of options.</dd> 
<dt>-v, --version</dt> 
<dd>Shows the version of wApua.</dd> 
<dt>-d <i>n</i>, --debug=<i>n</i></dt> 
<dd>Sets the level of debug output to <i>n</i>.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The system-wide default configuration can be changed in wApua::Config</p>
<p>Per-user configuration can be done by creating a <i>.wApuarc</i> file on Linux and other UNIX derivatives or clones or a <i>wApua.ini</i> file on Windows and MacOS 9 in your home directory.</p>
<p>See the example configuration <i>wApua.rc</i> which comes with wApua.</p> <h2>SEE ALSO</h2>
<p><b>wbmp2xbm</b>(1p), <b><a href="/docs/linux/man/3-lwp/">LWP</a></b>(3pm).</p>
<p>The wApua FAQ at &lt;http://fsinfo.noone.org/~abe/wApua/FAQ.html&gt;</p> <h2>KNOWN BUGS</h2>
<dl> 
<dt>Under some not yet exactly known circumstances, fetching a document from the internal cache takes very long.</dt> 

</dl> <h2>TODO</h2>
<dl> 
<dt>Supporting WML forms</dt> 
 
<dt>Global configuration file</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000, 2006, 2009 by Axel Beckert &lt;wapua@deuxchevaux.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02111-1301, USA.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL. It also came with wApua in the file <i>COPYING</i>.</p> <h2>AUTHOR</h2>
<p>wApua was written by Axel Beckert &lt;wapua@deuxchevaux.org&gt;</p> <h2>THANKS</h2>
<p>Thanks to Jindra Vavruska &lt;ok1fou@yahoo.com&gt; for many bug reports and suggestions.</p>

---
title: "qtvcp(1)"
name: "qtvcp"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qtvcp/"
description: "qtvcp – Qt-based virtual control panels"
---

<p>qtvcp – Qt-based virtual control panels</p> <h2>SYNOPSIS</h2>
<pre><code>qtvcp [OPTIONS] myfile.ui</code></pre><h2>DESCRIPTION</h2>
<p><b>QtVCP</b> is a system for creating user interfaces for LinuxCNC.</p>
<p>Full documentation at http://linuxcnc.org/docs/html/gui/qtvcp.html</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b>-c</b> [<i>&lt;NAME&gt;</i>]</dt> 
<dd>Set component name to NAME. Default is basename of UI file.</dd> 
<dt><b>-a</b></dt> 
<dd>Set the window to always be on top.</dd> 
<dt><b>-d</b></dt> 
<dd>Enable debug output.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose debug output.</dd> 
<dt><b>-q</b></dt> 
<dd>Enable only error debug output.</dd> 
<dt><b>-g</b> [<i>&lt;GEOMETRY&gt;</i>]</dt> 
<dd>Set geometry WIDTHxHEIGHT+XOFFSET+YOFFSET. Values are in pixel units, XOFFSET/YOFFSET is referenced from top left of screen. Use -g WIDTHxHEIGHT for just setting size or -g +XOFFSET+YOFFSET for just position. <p>Example: -g 200x400+0+100.</p> </dd> 
<dt><b>-H</b> [<i>&lt;FILE&gt;</i>]</dt> 
<dd>Execute HAL statements from FILE with halcmd after the component is set up and ready.</dd> 
<dt><b>-i</b></dt> 
<dd>Enable info output.</dd> 
<dt><b>-m</b></dt> 
<dd>Force panel window to maximize.</dd> 
<dt><b>-f</b></dt> 
<dd>Force panel window to fullscreen.</dd> 
<dt><b>-t</b> [<i>&lt;THEME&gt;</i>]</dt> 
<dd>Set Qt style. Default is system theme.</dd> 
<dt><b>-x</b> [<i>&lt;XID&gt;</i>]</dt> 
<dd>Reparent QtVCP into an existing window XID instead of creating a new top level window.</dd> 
<dt><b>--push_xid</b></dt> 
<dd>Reparent window into a plug add push the plug xid number to standardout.</dd> 
<dt><b>-u</b> [<i>&lt;USERMOD&gt;</i>]</dt> 
<dd>File path of user defined handler file.</dd> 
<dt><b>-o</b> [<i>&lt;USEROPTS&gt;</i>]</dt> 
<dd>Pass USEROPTS strings to handler under self.w.USEROPTIONS_ list variable.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>LinuxCNC(1)</b></p>
<p>Much more information about LinuxCNC and HAL is available in the LinuxCNC and HAL User Manuals, found at /usr/share/doc/LinuxCNC/.</p>
 <h2>BUGS</h2>
<p>None known at this time.</p> <h2>AUTHOR</h2>
<p>This man page written by andypugh, as part of the LinuxCNC project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/LinuxCNC/linuxcnc/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 andypugh. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

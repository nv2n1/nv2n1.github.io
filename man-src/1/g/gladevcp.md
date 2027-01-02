---
title: "gladevcp(1)"
name: "gladevcp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gladevcp/"
description: "GladeVCP – Virtual Control Panel for LinuxCNC based on Glade, Gtk and HAL widgets"
---

<p>GladeVCP – Virtual Control Panel for LinuxCNC based on Glade, Gtk and HAL widgets</p> <h2>SYNOPSIS</h2>
<pre><code>gladevcp [-g WxH+X+Y] [-c component-name] [-u handler] [-U useroption] [-H HAL-file] [-d] myfile.ui</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-g</b> <i>WxH+X+Y</i></dt> 
<dd>This sets the initial geometry of the root window. Use 'WxH' for just size, '+X+Y' for just position, or 'WxH+X+Y' for both. Size / position use pixel units. Position is referenced from top left.</dd> 
<dt><b>-c</b> <i>component-name</i></dt> 
<dd>Use <i>component-name</i> as the HAL component name. If the component name is not specified, the basename of the ui file is used.</dd> 
<dt><b>-u</b> <i>handler</i></dt> 
<dd>Instructs GladeVCP to inspect the Python script <i>handler</i> for event handlers, and connect them to signals in the ui file.</dd> 
<dt><b>-U</b> <i>useroption</i></dt> 
<dd>GladeVCP collects all <i>useroption</i> strings and passes them to the handler init() method as a list of strings without further inspection.</dd> 
<dt><b>-x</b> <i>XID</i></dt> 
<dd>Reparent GladeVCP into an existing window <i>XID</i> instead of creating a new top level window.</dd> 
<dt><b>-H</b> <i>halfile</i></dt> 
<dd>GladeVCP runs <i>HAL file</i> - a list of HAL commands - by executing <i>halcmd -c filename</i> after the HAL component is finalized.  </dd> 
<dt><b>-d</b></dt> 
<dd>enable debug output.  </dd> 
<dt><b>-R</b> <i>gtkrcfile</i></dt> 
<dd>explicitly load a gtkrc file.  </dd> 
<dt><b>-t</b> <i>THEME</i></dt> 
<dd>set gtk theme. Default is the <i>system</i> theme. Different panels can have different themes.  </dd> 
<dt><b>-m</b> <i>MAXIMUM</i></dt> 
<dd>force panel window to maximize. Together with the <i>-g geometry</i> option one can move the panel to a second monitor and force it to use all of the screen  </dd> 
<dt><b>-R</b></dt> 
<dd>explicitly deactivate workaround for a GTK bug which makes matches of widget and widget_class matches in GTK theme and gtkrc files fail. Normally not needed.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><i>GladeVCP</i> in the LinuxCNC documentation for a description of GladeVCP's capabilities and the associated HAL widget set, along with examples.</p>

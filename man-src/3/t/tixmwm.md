---
title: "tixMwm(3)"
name: "tixmwm"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixmwm/"
description: "tixMwm – Communicate with the Motif(tm) window manager."
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixMwm - Communicate with the Motif(tm) window manager.</p> <h2>SYNOPSIS</h2>
<pre><code>tixMwm option pathName ?args?</code></pre><h2>COMMAND OPTIONS</h2>
<dl> 
<dt><b>tixMwm decoration </b><i>pathName</i> ?<i>option</i>? ?<i>value ...</i>?</dt> 
<dd>When no options are given, this command returns the values of all the decorations options for the toplevel window with the <i>pathName</i>. <p>When only one option is given without specifying the value, the current value of that option is returned.</p> <p>When more than one &quot;option value&quot; pairs are passed to this command, the specified values will be assigned to the corresponding options. As a result, the appearance of the Motif decorations around the toplevel window will be changed.</p> <p>Possible options are: <b>-border</b>, <b>-menu</b>, <b>-maximize</b>, <b>-minimize</b>, <b>-resizeh</b> and <b>-title</b>. The value must be a Boolean value. The values returned by this command are undefined when the window is not managed by mwm.</p> </dd> 
<dt><b>tixMwm ismwmrunning </b><i>pathName</i></dt> 
<dd>This returns true if mwm is running on the screen where the specified window is located, false otherwise.</dd> 
<dt><b>tixMwm protocol </b><i>pathName</i></dt> 
<dd>When no additional options are given, this command returns all protocols associated with this toplevel window.</dd> 
<dt><b>tixMwm protocol </b><i>pathName </i><b>activate</b><i> protocol_name</i></dt> 
<dd>Activate the mwm protocol message in mwm's menu.</dd> 
<dt><b>tixMwm protocol </b><i>pathName </i><b>add</b><i> protocol_name menu_message</i></dt> 
<dd>Add a new mwm protocol message for this toplevel window. The message is identified by the string name specified in <i>protocol_name</i>. A menu item will be added into mwm's menu as specified by <i>menu_message</i>. Once a new mwm protocol message is added to a toplevel, it can be caught by the TK <b>wm protocol</b> command. Here is an example: tixMwm protocol . add MY_PRINT_HELLO \ <br/> {&quot;Print Hello&quot; _H Ctrl&lt;Key&gt;H} wm protocol . MY_PRINT_HELLO {puts Hello}</dd> 
<dt><b>tixMwm protocol </b><i>pathName </i><b>deactivate</b><i> protocol_name</i></dt> 
<dd>Deactivate the mwm protocol message in mwm's menu.</dd> 
<dt><b>tixMwm protocol </b><i>pathName </i><b>delete</b><i> protocol_name</i></dt> 
<dd>Delete the mwm protocol message from mwm's menu. Please note that the window manager protocol handler associated with this protocol (by the <b>wm protocol</b> command) is not deleted automatically. You have to delete the protocol handle explicitly. E.g.: tixMwm protocol . delete MY_PRINT_HELLO wm protocol . MY_PRINT_HELLO {}</dd>
</dl> <h2>BUGS</h2>
<p>On some versions of Mwm, the <b>-border</b> will not disappear unless <b>-resizeh</b> is turned off. Also, the -title will not disappear unless all of <b>-title</b>, <b>-menu</b>, <b>-maximize</b> and <b>-minimize</b> are turned off.</p> <h2>KEYWORDS</h2>
<p>Tix(n)</p>

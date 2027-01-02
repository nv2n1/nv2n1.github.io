---
title: "fsdialog(3)"
name: "fsdialog"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fsdialog/"
description: "fsdialog – dialog boxes for the user to select a file or directory."
---

<p>fsdialog – dialog boxes for the user to select a file or directory.</p> <h2>SYNOPSIS</h2>
<p>package require Tk 8.6.6</p><p>package require fsdialog 1.0</p><p>ttk::fsdialog configfile ?name?</p><p>ttk::fsdialog history ?name ...?</p><p>ttk::fsdialog preferences ?option? ?value option value ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>fsdialog</b> package installs direct replacements for the original <b>tk_getOpenFile</b>, <b>tk_getSaveFile</b>, and <b>tk_chooseDirectory</b> commands of Tk. The replacements provide more advanced features for user interaction. See the manual pages of the original commands for the details on their usage.</p>
<p>To control the advanced features, the package provides some additional commands.</p>
<dl> 
<dt><b>ttk::fsdialog</b> <b>configfile</b> ?<i>name</i>?</dt> 
<dd>Specify a configuration file for the dialogs to automatically store and retrieve the preference settings and history. By default, the package will use the file &quot;.config/tcltk/fsdialog.cfg&quot;, but only if that file exists. Calling this command without the <i>name</i> argument will create the default configuration file, so it is guaranteed to be used. Specify an empty string for <i>name</i> to prevent the use of the default configuration file, even if it exists.</dd> 
<dt><b>ttk::fsdialog</b> <b>history</b> ?<i>name</i> <i>...</i>?</dt> 
<dd>Get or seed the list of files and directories that will be presented to the user in various drop-down lists. That list is normally maintained automatically, but this command makes it available for external storage and loading.</dd> 
<dt><b>ttk::fsdialog</b> <b>preferences</b> ?<i>option</i>? ?<i>value</i> <i>option</i> <i>value</i> <i>...</i>?</dt> 
<dd>Configure preference settings. This command is provide for situations where the use of a specific configuration file for the file system dialogs is not desired. For example, when the preferences are going to be stored as part of the overall application configuration. <p>If no <i>name</i> or <i>value</i> arguments are supplied, the command returns a list containing alternating option names and values for the channel. If <i>name</i> is supplied but no <i>value</i> then the command returns the current value of the given option. If one or more pairs of <i>name</i> and <i>value</i> are supplied, the command sets each of the named options to the corresponding <i>value</i>; in this case the return value is an empty string.</p> <p>The following settings are available:</p> </dd>
</dl> <dl> 
<dt><b>details</b> <i>boolean</i></dt> 
<dd>Show the short (0) or long (1) version of the file list. Default: 0.</dd> 
<dt><b>duopane</b> <i>boolean</i></dt> 
<dd>Combine files and directories in a single pane (0) or show directories in a separate pane (1). Default: 0.</dd> 
<dt><b>hidden</b> <i>boolean</i></dt> 
<dd>Show hidden files and directories. Default: 0.</dd> 
<dt><b>mixed</b> <i>boolean</i></dt> 
<dd>List directories before files (0) or list all entries without making a distinction between files and directories (1). This setting only has effect when files and directories are shown in a single pane. Default: 0.</dd> 
<dt><b>reverse</b> <i>boolean</i></dt> 
<dd>Show the entries in reverse sorting order. Default: 0.</dd> 
<dt><b>sort</b> <i>property</i></dt> 
<dd>Select which property to use for sorting the entries in the file pane. The directory pane is always sorted by name. Possible values are <b>name</b>, <b>date</b>, and <b>size</b>. Default: name.</dd>
</dl> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2018 Schelte Bron
</pre>

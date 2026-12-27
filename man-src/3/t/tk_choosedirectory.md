---
title: "tk_chooseDirectory(3)"
name: "tk_choosedirectory"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_choosedirectory/"
description: "tk_chooseDirectory – pops up a dialog box for the user to select a directory."
---

<p>tk_chooseDirectory – pops up a dialog box for the user to select a directory.</p> <h2>SYNOPSIS</h2>
<p>tk_chooseDirectory ?option value ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The procedure <b>tk_chooseDirectory</b> pops up a dialog box for the user to select a directory. The following <i>option-value</i> pairs are possible as command line arguments:</p>
<dl> 
<dt><b>-command</b><i> string</i></dt> 
<dd>Specifies the prefix of a Tcl command to invoke when the user closes the dialog after having selected an item. This callback is not called if the user cancelled the dialog. The actual command consists of <i>string</i> followed by a space and the value selected by the user in the dialog. This is only available on macOS.</dd> 
<dt><b>-initialdir</b><i> dirname</i></dt> 
<dd>Specifies that the directories in <i>directory</i> should be displayed when the dialog pops up. If this parameter is not specified, the initial directory defaults to the current working directory on non-Windows systems and on Windows systems prior to Vista. On Vista and later systems, the initial directory defaults to the last user-selected directory for the application. If the parameter specifies a relative path, the return value will convert the relative path to an absolute path.</dd> 
<dt><b>-message</b><i> string</i></dt> 
<dd>Specifies a message to include in the client area of the dialog. This is only available on macOS.</dd> 
<dt><b>-mustexist</b><i> boolean</i></dt> 
<dd>Specifies whether the user may specify non-existent directories. If this parameter is true, then the user may only select directories that already exist. The default value is <i>false</i>.</dd> 
<dt><b>-parent</b><i> window</i></dt> 
<dd>Makes <i>window</i> the logical parent of the dialog. The dialog is displayed on top of its parent window. On macOS, this turns the file dialog into a sheet attached to the parent window.</dd> 
<dt><b>-title</b><i> titleString</i></dt> 
<dd>Specifies a string to display as the title of the dialog box. If this option is not specified, then a default title will be displayed.</dd>
</dl> <h2>EXAMPLE</h2> <pre>set dir [<b>tk_chooseDirectory</b> \
        -initialdir ~ -title &quot;Choose a directory&quot;]
if {$dir eq &quot;&quot;} {
   label .l -text &quot;No directory selected&quot;
} else {
   label .l -text &quot;Selected $dir&quot;
}</pre> <h2>SEE ALSO</h2>
<p>tk_getOpenFile(3tk), tk_getSaveFile(3tk)</p> <h2>KEYWORDS</h2>
<p>directory, selection, dialog, platform-specific</p>

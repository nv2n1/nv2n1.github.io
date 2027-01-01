---

title: "parcellite(1)"
name: "parcellite"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parcellite/"
description: "Parcellite – Lightweight GTK+ Clipboard Manager"
---

<p>Parcellite – Lightweight GTK+ Clipboard Manager</p> <h2>SYNOPSIS</h2>
<pre><code>parcellite [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>Parcellite</b> is a lightweight GTK+ clipboard manager. This is a stripped down, basic-features-only clipboard manager with a small memory footprint for those who like simplicity.</p>
<p><b>Parcellite</b> features a clipboard CLI. Unrecognized options and the contents of your standard input get copied to your clipboard. See <b>CLI EXAMPLES</b>.</p>
<p><b>Look at the tool tips by hovering over each item in the prefrences dialog.</b></p> <h2><b>OPTIONS</b></h2>
<dl> 
<dt><b>-?, <b>--help</b></b></dt> 
<dd>Show help options</dd> 
<dt>Parcellite by default runs as daemon. In this mode <b>Parcellite</b> will keep your clipboard</dt> 
<dd>and primary contents safe. It also displays the status Icon (depending on -n) and preferences.</dd> 
<dt><b>-n, <b>--no-icon</b></b></dt> 
<dd>Do not use status icon</dd> 
<dt><b>-c, <b>--clipboard</b></b></dt> 
<dd>Print clipboard contents <b>-p, <b>--primary</b></b> <b>Print primary contents</b></dd>
</dl> <h2>ACTIONS</h2>
<p><b>Parcellite's</b> actions perform commands using the contents of your clipboard. &quot;<b>%s</b>&quot; in the command is replaced with the clipboard contents. Use double quotes &quot;<b>%s</b>&quot; to expand env variables like $HOME to /home/your_name Use single quotes '%s' to feed your action with env variables without shell expansion. Use %% if you want a literal %. See the man page for gnuC printf (man 2 printf) for more information.</p> <h2>CLI EXAMPLES</h2><p> echo &quot;copied to clipboard&quot; | parcellite <br/> parcellite &quot;copied to clipboard&quot; <br/> echo &quot;copied to clipboard&quot; | parcellite -c</p> <h2>Hotkeys</h2><p> The available hotkey modifiers are &lt;Ctrl&gt;, &lt;Alt&gt; &lt;Shift&gt;, &lt;Release&gt;, &lt;Meta&gt;, &lt;Super&gt;, &lt;Hyper&gt;, &lt;Mod[1-5]&gt;</p> <h2>Preferences</h2>
<p>Right-click on the parcellite icon in the systray to access the preferences.</p>
 <h2>Behavior Tab</h2>
<dl> 
<dt><b>Clipboards</b></dt> 
<dd>generally checking all these boxes is appropriate.</dd> 
<dt><b>History</b></dt> 
<dd>Check 'Save history' to save history on close. <br/> 'Position history' - Set the location where history appears. If unchecked, appears where the mouse is. <br/> 'X' - X location in pixels. 0 is top of screen. <br/> 'Y' - Y location in pixels. 0 is left of screen. <p> <br/> 'Max Data Size (MB)' - Set Maximum amount of data to copy for each entry in MBytes. 0 is no limit.</p> </dd> 
<dt><b>Miscellaneous</b></dt> 
<dd>'Search As You Type' - If checked, does a search-as-you-type. Turns red if not found. Goes to top (Alt-E) line when no chars are entered for search <p> <br/> 'Case Sensitive Search' - If checked, does case sensitive search.</p> <p> <br/> 'Ignore Whitespace Only' - If checked, will ignore any clipboard additions that contain only whitespace.</p> <p> <br/> 'Trim Whitespace' - If checked, will trim whitespace from beginning and end of entry.</p> <p> <br/> 'Trim Newlines' - If checked, will replace newlines with spaces.</p>  </dd>
</dl> <h2>Display Tab</h2>
<dl> 
<dt> <br/> 'Show in Single line' does nothing.</dt> 
 
<dt> <br/> 'Show in reverse order' reverses the history so the first entry is last and the last is first.</dt> 
 
<dt> <br/> 'Persistent History' Adds a list that is permanent and never goes away.</dt> 
 
<dt> <br/> 'Persistent As Separate List' Enables the persistent history hotkey, and the persistent history will appear with this key.</dt> 
 
<dt> <br/> 'Persistent On Top' If the above option is checked, this has no effect. Otherwise, if this option is checked the Persistent History will appear on the top of the list. Unchecked, it appears on the bottom.</dt> 
 
<dt> <br/> 'Paste All Entry Delimiter' Delimiter to denote start of a history entry.</dt> 
 
<dt> <br/> 'Alternate Non-printing Display' If checked, displays tabs, newlines, and spaces with alternate characters.</dt> 
 
<dt> <br/> 'Omit items' refers to omitting characters that don't fit in the history window width. This is for display only.</dt> 
 
<dt> <br/> 'Multiuser' If checked, enables checking for multiple users.</dt> 
 
<dt> <br/> 'Parcellite Icon Name' Sets the name of the Parcellite icon. This name is used by gnome, which usually looks in /usr/share/pixmaps. See the Open Desktop Spec for more details.</dt> 

</dl> <h2>History Dialog Behavior</h2>
<dl> 
<dt>Use the Ctrl or Shift key in conjunction with right-click.</dt> 
 
<dt>If you hold Ctrl, then it toggles the delete on a single item.</dt> 
 
<dt>If you hold Shift while holding down right-click (this is like a right-drag), then it toggles each item as it enters the item.</dt> 
 
<dt>To complete the delete, hit enter.</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Website: http://parcellite.sourceforge.net</p> <h2>AUTHOR</h2>
<p>Written by Gilberto &quot;Xyhthyx&quot; Miralla &lt;xyhthyx@gmail.com&gt;. Gilberto is no longer maintaining the project. 'Rickyrockrat' is his replacement.</p> <h2>BUGS</h2>
<p>Please include your ~/.config/parcellite/parcelliterc file when filing a bug. This will give me your preferences. <br/> Please report any bugs to the bug tracker via this web page: <br/> http://sourceforge.net/projects/parcellite/support <br/> Click on 'Bugs' under 'Project Trackers' to file a bug if you are registered with Source Forge. If not, email rickyrockrat (rickyrockrat at users.sourceforge.net), or click the 'project administers' in the link above.</p>

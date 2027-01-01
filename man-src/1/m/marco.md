---

title: "marco(1)"
name: "marco"
section: "1"
letter: "m"
url: "/docs/linux/man/1-marco/"
description: "Marco – The MATE Window Manager"
---

<p>Marco – The MATE Window Manager</p> <h2>SYNOPSIS</h2>
<pre><code>marco [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Marco is a minimal X window manager that uses GTK+ for drawing window frames. It is aimed at non-technical users and is designed to integrate well with the MATE desktop. Marco is a plain window manager for the adult in you; Many window managers are like Marshmallow Froot Loops, Marco is like Cheerios. It lacks some features that may be expected by traditional UNIX or other technical users; these users may want to investigate other available window managers for use with MATE or as a standalone window manager.</p>
<p>Marco supports several somewhat advanced but common features such as Window Shading/Roll-Up, Window/Edge Snapping, Vertical and Horizontal Maximize, Always-On-Top, Sloppy/Mouse Focus and Raising, and many more... Well, not a lot, but some more.</p>
<p>This manual page documents the <b>marco</b> command.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d, --display=DISPLAY</b></dt> 
<dd>X display to use.</dd> 
<dt><b>--sync</b></dt> 
<dd>Make X calls synchronous.</dd> 
<dt><b>--replace</b></dt> 
<dd>Replace the currently running window manager with Marco.</dd> 
<dt><b>--sm-disable</b></dt> 
<dd>Disable the connection to the session manager.</dd> 
<dt><b>--sm-client-id=ID</b></dt> 
<dd>Specify a session management ID.</dd> 
<dt><b>--sm-save-file=FILENAME</b></dt> 
<dd>Restore from a session management savefile. <br/> If no path is specified <b>marco</b> will look in ~/.config/mate-session/saved-session/</dd> 
<dt><b>-c, --composite</b></dt> 
<dd>Turn compositing ON. You may also use this option to start <b>marco</b> with composite &quot;true transparency&quot; effects.</dd> 
<dt><b>--no-composite</b></dt> 
<dd>Turn compositing OFF. You may also use this option to start <b>marco</b> without compositing effects.</dd> 
<dt><b>--no-force-fullscreen</b></dt> 
<dd>Do not create fullscreen windows without decorations.</dd> 
<dt><b>--no-keybindings</b></dt> 
<dd>Have all keybindings disabled on startup.</dd> 
<dt><b>--version</b></dt> 
<dd>Print current version information and exit.</dd> 
<dt><b>-?, -h, --help</b></dt> 
<dd>Print standard command line options.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Marco configuration can be found via the main MATE menus, under &quot;<i>System</i>-&gt;<i>Preferences</i>-&gt;<i>Windows</i>&quot; and &quot;<i>System</i>-&gt;<i>Preferences</i>-&gt;<i>Keyboard Shortcuts</i>&quot; or by running the commands <b>mate-window-properties</b> and <b>mate-keybinding-properties</b> respectively. Advanced configuration can also be achieved directly, via <b>dconf-editor</b> under &quot;/<i>org</i>/<i>mate</i>/<i>marco</i>/&quot;.</p> <h2>BUGS</h2> <h3>Should you encounter any bugs, they may be reported at:</h3>
<p>http://github.com/mate-desktop/marco/issues</p> <h2>AUTHORS</h2> <h3>This Man Page has been updated/re-written for the MATE Desktop Environment by:</h3>
<p>Adam Erdman &lt;hekel@archlinux.info&gt; (2014)</p> <h2>HISTORY</h2> <h3>Portions of this manual page were originally written by Luke Morton and Philip O'Brien (2006) for Metacity, but do not bear resemblance to preceding documentation.</h3> <h2>SEE ALSO</h2> <h3>Further information may also be available at: http://wiki.mate-desktop.org/docs</h3>
<p><b><a href="/docs/linux/man/1-marco-message/">marco-message</a></b>(1), <b><a href="/docs/linux/man/1-marco-theme-viewer/">marco-theme-viewer</a></b>(1), <b><a href="/docs/linux/man/1-marco-window-demo/">marco-window-demo</a></b>(1)</p>

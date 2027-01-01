---

title: "muffin(1)"
name: "muffin"
section: "1"
letter: "m"
url: "/docs/linux/man/1-muffin/"
description: "MUFFIN – Clutter based compositing GTK2 Window Manager"
---

<p>MUFFIN – Clutter based compositing GTK2 Window Manager</p> <h2>SYNOPSIS</h2>
<pre><code>MUFFIN [--display=DISPLAY] [--replace] [--sm-client-id=ID] [--sm-disable] [--sm-save-file=FILENAME] [--version] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly <b>MUFFIN<i>.</i></b></p>
<p><b>MUFFIN</b> is a minimal X window manager aimed at nontechnical users and is designed to integrate well with the Cinnamon desktop. <b>MUFFIN</b> lacks some features that may be expected by traditional UNIX or other technical users; these users may want to investigate other available window managers for use with Cinnamon or standalone.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--display=DISPLAY</b></dt> 
<dd>Connect to X display <i>DISPLAY</i>.</dd> 
<dt><b>--replace</b></dt> 
<dd>a window manager which is running is replaced by <b>MUFFIN</b>. Users are encouraged to change the Cinnamon window manager by running the new WM with the --replace or -replace option, and subsequently saving the session.</dd> 
<dt><b>--sm-client-id=ID</b></dt> 
<dd>Specify a session management <i>ID</i>.</dd> 
<dt><b>--sm-disable</b></dt> 
<dd>Disable the session management.</dd> 
<dt><b>--sm-save-file=FILENAME</b></dt> 
<dd>Load a session from <i>FILENAME</i>.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number.</dd> 
<dt><b>-?, --help</b></dt> 
<dd>Show summary of options.</dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>MUFFIN</b> configuration can be found under <i>Preferences</i>-&gt;<i>Windows</i> and <i>Preferences</i>-&gt;<i>Keyboard Shortcuts</i> on the menu-panel. Advanced configuration can be achieved directly through gsettings.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-muffin-message/">MUFFIN-message</a></b>(1)</p> <h2>AUTHOR</h2>
<p>The original manual page was written by Thom May &lt;thom@debian.org&gt;. It was updated by Akira TAGOH &lt;tagoh@debian.org&gt; for the Debian GNU/Linux system (with permission to use by others), and then updated by Luke Morton and Philip O'Brien for inclusion in MUFFIN.</p>

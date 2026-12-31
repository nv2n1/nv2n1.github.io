---

title: "mutter(1)"
name: "mutter"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mutter/"
description: "MUTTER – Clutter based compositing GTK2 Window Manager"
---

<p>MUTTER – Clutter based compositing GTK2 Window Manager</p> <h2>SYNOPSIS</h2>
<pre><code>mutter [--display=DISPLAY] [--sm-client-id=ID] [--sm-disable] [--sm-save-file=FILENAME] [--version] [--help] [[--] command [argument...]]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly <b>mutter<i>.</i></b></p>
<p><b>mutter</b> is a minimal X window manager aimed at nontechnical users and is designed to integrate well with the GNOME desktop. <b>mutter</b> lacks some features that may be expected by traditional UNIX or other technical users; these users may want to investigate other available window managers for use with GNOME or standalone.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--display=DISPLAY</b></dt> 
<dd>Connect to X display <i>DISPLAY</i>.</dd> 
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
<p><b>mutter</b> configuration can be found under <i>Preferences</i>-&gt;<i>Windows</i> and <i>Preferences</i>-&gt;<i>Keyboard Shortcuts</i> on the menu-panel. Advanced configuration can be achieved directly through gsettings.</p> <h2>AUTHOR</h2>
<p>The original manual page was written by Thom May &lt;thom@debian.org&gt;. It was updated by Akira TAGOH &lt;tagoh@debian.org&gt; for the Debian GNU/Linux system (with permission to use by others), and then updated by Luke Morton and Philip O'Brien for inclusion in mutter.</p>

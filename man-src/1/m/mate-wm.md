---

title: "mate-wm(1)"
name: "mate-wm"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mate-wm/"
description: "mate-wm – Start the window manager configured by the user"
---

<p>mate-wm – Start the window manager configured by the user</p> <h2>SYNOPSIS</h2>
<pre><code>mate-wm [--default-wm=WINDOWMANAGER] [--sm-client-id=ID]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mate-wm</b> program starts the window manager configured by the user. If the user has not chosen a window manager it will launch a MATE compliant window manager.</p> <h2>USAGE</h2>
<p>The user can define his preferred window manager with the <b>/</b><i>org</i><b>/</b><i>mate</i><b>/</b><i>desktop</i><b>/</b><i>session</i><b>/</b><i>required-components</i><b>/</b><i>windowmanager</i> dconf key. The value of this key should be the name of the desktop file of the desired window manager, without its <b>.desktop</b> extension. If this key is set to <b>mate-wm</b>, then <b>mate-wm</b> will simply look for an appropriate window manager. The user can also override the selection of a window manager by setting the <b>WINDOW_MANAGER</b> environment variable.</p>
<p>If the <b>--default-wm</b> option is used, <b>mate-wm</b> will use <b>WINDOWMANAGER</b> as window manager if the <b>WINDOW_MANAGER</b> environment variable is not set and if the <b>/</b><i>org</i><b>/</b><i>mate</i><b>/</b><i>desktop</i><b>/</b><i>session</i><b>/</b><i>required-components</i><b>/</b><i>windowmanager</i> dconf key does not define a specific window manager, or if the configured window manager cannot be found.</p>
<p>The <b>--sm-client-id</b> option is translated to an appropriate option depending on which window manager will be started.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>--default-wm=WINDOWMANAGER</b></dt> 
<dd>Define the default window manager to start if no window manager is configured, or if the configured window manager cannot be found.</dd> 
<dt><b>--sm-client-id=ID</b></dt> 
<dd>Specify the session management <i>ID</i> when connecting to the session manager.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><i>mate-wm</i> uses the value of the <b>WINDOW_MANAGER</b> environment variable to let the user override the configured window manager.</p> <h2>BUGS</h2> <h3>Should you encounter any bugs, they may be reported at:</h3>
<p>http://github.com/mate-desktop/mate-session-manager/issues</p> <h2>AUTHORS</h2> <h3>This Man Page has been updated for the MATE Desktop Environment by:</h3>
<p>Adam Erdman &lt;hekel@archlinux.info&gt; (2014)</p> <h2>HISTORY</h2> <h3>This Manual was originally written for gnome-session by:</h3>
<pre>Miguel de Icaza &lt;miguel@helixcode.com&gt; (2000)
Vincent Untz &lt;vuntz@gnome.org&gt; (2009-2010)</pre> <h2>SEE ALSO</h2> <h3>Further information may also be available at: http://wiki.mate-desktop.org/docs</h3>
<p><b><a href="/docs/linux/man/1-mate-session-properties/">mate-session-properties</a>(1),</b> <b><a href="/docs/linux/man/1-mate-session-save/">mate-session-save</a>(1),</b> <b><a href="/docs/linux/man/1-mate-session/">mate-session</a>(1)</b></p>

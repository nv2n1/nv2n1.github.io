---

title: "mate-session(1)"
name: "mate-session"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mate-session/"
description: "mate-session – Start the MATE Desktop Environment."
---

<p>mate-session – Start the MATE Desktop Environment.</p> <h2>SYNOPSIS</h2>
<pre><code>mate-session [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mate-session</b> program starts up the MATE desktop environment. This command is typically executed by your Login/Display Manager (like GDM, LXDM, XDM, SLiM, or from your X startup scripts like .xinitrc). It will load either your saved session, or it will provide a default session for the user as defined by the system administrator (or the default MATE installation on your system).</p>
<p>The default session is defined in the dconf keys under <b>/</b><i>org</i><b>/</b><i>mate</i><b>/</b><i>desktop</i><b>/</b><i>session</i><b>/</b> <br/> When saving a session, <b>mate-session</b> saves the currently running applications in the <b>~/.config/mate-session/saved-session</b> directory of the users /home.</p>
<p><b>mate-session</b> is an X11 session manager. It can manage MATE applications as well as any other X11 SM compliant ones.</p>
 <h2>OPTIONS</h2> <h3>The following options are supported:</h3>
<dl> 
<dt><b>-a, --autostart=DIR</b></dt> 
<dd>Start all applications defined in &quot;<b>DIR</b>&quot;, instead of starting the applications defined in <b>/</b><i>org</i><b>/</b><i>mate</i><b>/</b><i>desktop</i><b>/</b><i>session</i><b>/</b><i>default-session</i> <br/> Multiple <b>--autostart</b> options can be passed.</dd> 
<dt><b>-f, --failsafe</b></dt> 
<dd>Run in fail-safe mode. User-specified applications will not be started.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable debugging code.</dd> 
<dt><b>--display=DISPLAY</b></dt> 
<dd>X display to use.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit.</dd> 
<dt><b>-?, -h, --help</b></dt> 
<dd>Print standard command line options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Print all command line options.  </dd>
</dl> <h2>ENVIRONMENT</h2> <h3><b>mate-session</b> sets several environment variables for the use of its child processes:</h3>
<p><b>SESSION_MANAGER</b></p>
<dl> 
 
<dd>This variable is used by session-manager aware clients to contact mate-session.</dd>
</dl>
<p><b>DISPLAY</b></p>
<dl> 
 
<dd>This variable is set to the X display being used by <b>mate-session</b>. Note that if the --display option is used this might be different from the setting of the environment variable when mate-session is invoked.  </dd>
</dl> <h2>FILES</h2>
<pre><b>~/.config/autostart</b>
<b>/usr/share/autostart</b>
<b>/usr/share/mate/autostart</b></pre>
<dl> 
 
<dd>The applications defined in the above directories will be started on login. <b><a href="/docs/linux/man/1-mate-session-properties/">mate-session-properties</a>(1)</b> can be used to easily configure them.</dd>
</dl>
<p><b>~/.config/mate-session/saved-session</b></p>
<dl> 
 
<dd>This directory contains the list of applications of the saved session.</dd>
</dl> <h2>BUGS</h2> <h3>Should you encounter any bugs, they may be reported at:</h3>
<p>http://github.com/mate-desktop/mate-session-manager/issues</p> <h2>AUTHORS</h2> <h3>This Manual page was originally written for gnome-session by:</h3>
<pre>Miguel de Icaza &lt;miguel@helixcode.com&gt; (2000)
Vincent Untz &lt;vuntz@gnome.org&gt; (2009-2010)</pre> <h3>It has been updated for the MATE Desktop Environment by:</h3>
<p>Adam Erdman &lt;hekel@archlinux.info&gt; (2014)</p> <h2>SEE ALSO</h2> <h3>Further information may also be available at: http://wiki.mate-desktop.org/docs</h3>
<p><b><a href="/docs/linux/man/1-mate-session-properties/">mate-session-properties</a>(1),</b> <b><a href="/docs/linux/man/1-mate-session-save/">mate-session-save</a>(1),</b> <b><a href="/docs/linux/man/1-mate-wm/">mate-wm</a>(1)</b></p>

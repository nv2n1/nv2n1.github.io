---
title: "budgie-session(1)"
name: "budgie-session"
section: "1"
letter: "b"
url: "/docs/linux/man/1-budgie-session/"
description: "budgie-session – Start the budgie desktop environment"
---

<p>budgie-session – Start the budgie desktop environment</p> <h2>SYNOPSIS</h2>
<pre><code>budgie-session [-a|--autostart=DIR] [--session=SESSION] [--failsafe|-f] [--debug] [--whale]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>budgie-session</i> program starts up the budgie desktop environment. This command is typically executed by your login manager (either gdm, xdm, or from your X startup scripts). It will load either your saved session, or the default budgie installation on your system. Note that <i>budgie-session</i> is a wrapper script for <i>budgie-session-binary</i>.</p>
<p><b>$XDG_CONFIG_HOME/budgie-session/sessions</b>, <b>$XDG_CONFIG_DIRS/budgie-session/sessions</b> and <b>$XDG_DATA_DIRS/budgie-session/sessions</b>.</p>
<p>When saving a session, <i>budgie-session</i> saves the currently running applications in the <b>$XDG_CONFIG_HOME/budgie-session/saved-session</b> directory. Saving sessions is only supported with the legacy non-systemd startup method.</p>
<p><i>budgie-session</i> is an X11R6 session manager. It can manage budgie applications as well as any X11R6 SM compliant application.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><i>--autostart=DIR</i></dt> 
<dd>The directory <b>DIR</b> to be searched for autostart .desktop files. This option can be used multiple times. When this option is present, then default autostart directories will not be searched.</dd> 
<dt><i>--session=SESSION</i></dt> 
<dd>Use the applications defined in <b>SESSION.session</b>. If not specified, <b>budgie.session</b> will be used.</dd> 
<dt><i>--builtin</i></dt> 
<dd>Use the legacy non-systemd method of managing the user session.</dd> 
<dt><i>--failsafe</i></dt> 
<dd>Run in fail-safe mode. User-specified applications will not be started.</dd> 
<dt><i>--debug</i></dt> 
<dd>Enable debugging code.</dd> 
<dt><i>--whale</i></dt> 
<dd>Show the fail whale in a dialog for debugging it.</dd>
</dl> <h2>SESSION DEFINITION</h2>
<p>Sessions are defined in <b>.session</b> files, that are using a .desktop-like format, with the following keys in the <b>budgie Session</b> group:</p>
<dl> 
<dt><i>Name</i></dt> 
<dd>Name of the session. This can be localized.</dd> 
<dt><i>RequiredComponents</i></dt> 
<dd>List of component identifiers (desktop files) that are required by the session. The required components will always run in the session.</dd>
</dl>
<p>Here is an example of a session definition:</p>

<pre>[budgie Session]
Name=budgie
RequiredComponents=budgie-desktop;gnome-settings-daemon;
</pre>
<p>The <b>.session</b> files are looked for in <b>$XDG_CONFIG_HOME/budgie-session/sessions</b>, <b>$XDG_CONFIG_DIRS/budgie-session/sessions</b> and <b>$XDG_DATA_DIRS/budgie-session/sessions</b>.</p>
<p>It is best to use <i>--builtin</i> if session customizations are required. This is due to the way that budgie currently defines the components that will be started on each session type.</p> <h2>ENVIRONMENT</h2>
<p><i>budgie-session</i> sets several environment variables for the use of its child processes:</p>
<p><b>SESSION_MANAGER</b></p>
<dl> 
 
<dd>This variable is used by session-manager aware clients to contact budgie-session.</dd>
</dl>
<p><b>DISPLAY</b></p>
<dl> 
 
<dd>This variable is set to the X display being used by <i>budgie-session</i>. Note that if the <i>--display</i> option is used this might be different from the setting of the environment variable when budgie-session is invoked.</dd>
</dl>
<p>Behavior of <i>budgie-session</i> ifself can be modified via the following environment variable:</p>
<p><b>GNOME_SESSION_AUTOSTART_DIR</b></p>
<dl> 
 
<dd>This variable specifies a list of directories to the searched for autostart files. This variable overrides all directories specified via the <i>--autostart</i> option, as well as all default autostart directories.</dd>
</dl> <h2>FILES</h2>
<p><b>$XDG_CONFIG_HOME/autostart</b> <b>$XDG_CONFIG_DIRS/autostart</b> <b>/usr/share/gnome/autostart</b></p>
<dl> 
 
<dd>Applications defined via .desktop files in those directories will be started on login.</dd>
</dl>
<p><b>$XDG_CONFIG_HOME/budgie-session/sessions</b> <b>$XDG_CONFIG_DIRS/budgie-session/sessions</b> <b>$XDG_DATA_DIRS/budgie-session/sessions</b></p>
<dl> 
 
<dd>These directories contain the <b>.session</b> files that can be used with the <i>--session</i> option.</dd>
</dl>
<p><b>$XDG_CONFIG_HOME/budgie-session/saved-session</b></p>
<dl> 
 
<dd>This directory contains the list of applications of the saved session.</dd>
</dl> <h2>BUGS</h2>
<p>If you find bugs in the <i>budgie-session</i> program, please report these on https://github.com/buddiesofbudgie/budgie-session/issues.</p> <h2>SEE ALSO</h2>
<p><b>budgie-session-quit(1)</b></p>

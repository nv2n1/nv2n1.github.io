---
title: "cinnamon-session-cinnamon2d(1)"
name: "cinnamon-session-cinnamon2d"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cinnamon-session-cinnamon2d/"
description: "cinnamon-session – Start the GNOME desktop environment"
---

<p>cinnamon-session – Start the GNOME desktop environment</p> <h2>SYNOPSIS</h2>
<pre><code>cinnamon-session [-a|--autostart=DIR] [--session=SESSION] [--failsafe|-f] [--debug] [--whale]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>cinnamon-session</i> program starts up the GNOME desktop environment. This command is typically executed by your login manager (either mdm, xdm, or from your X startup scripts). It will load either your saved session, or it will provide a default session for the user as defined by the system administrator (or the default GNOME installation on your system).</p>
<p>The default session is defined in <b>gnome.session</b>, a .desktop-like file that is looked for in <b>$XDG_CONFIG_HOME/cinnamon-session/sessions</b>, <b>$XDG_CONFIG_DIRS/cinnamon-session/sessions</b> and <b>$XDG_DATA_DIRS/cinnamon-session/sessions</b>.</p>
<p>When saving a session, <i>cinnamon-session</i> saves the currently running applications in the <b>$XDG_CONFIG_HOME/cinnamon-session/saved-session</b> directory.</p>
<p><i>cinnamon-session</i> is an X11R6 session manager. It can manage GNOME applications as well as any X11R6 SM compliant application.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><i>--autostart=DIR</i></dt> 
<dd>Start all applications defined in <i>DIR</i>, instead of starting the applications defined in <b>gnome.session</b>, or via the <i>--session</i> option. Multiple <i>--autostart</i> options can be passed.</dd> 
<dt><i>--session=SESSION</i></dt> 
<dd>Use the applications defined in <b>SESSION.session</b>. If not specified, <b>gnome.session</b> will be used.</dd> 
<dt><i>--failsafe</i></dt> 
<dd>Run in fail-safe mode. User-specified applications will not be started.</dd> 
<dt><i>--debug</i></dt> 
<dd>Enable debugging code.</dd> 
<dt><i>--whale</i></dt> 
<dd>Show the fail whale in a dialog for debugging it.</dd>
</dl> <h2>SESSION DEFINITION</h2>
<p>Sessions are defined in <b>.session</b> files, that are using a .desktop-like format, with the following keys in the <b>GNOME Session</b> group:</p>
<dl> 
<dt><i>Name</i></dt> 
<dd>Name of the session. This can be localized.</dd> 
<dt><i>RequiredComponents</i></dt> 
<dd>List of component identifiers (desktop files) that are required by the session. The required components will always run in the session.</dd> 
<dt><i>RequiredProviders</i></dt> 
<dd>List of task providers that are required by the session. A default provider for each task has to be defined with a <i>DefaultProvider-TASK</i> key; the provider can be overridden by required components, the saved session or autostart applications. The task providers will always run in the session.</dd> 
<dt><i>DefaultProvider-TASK</i></dt> 
<dd>Identifier (desktop file) of the default provider for <b>TASK</b>. If no provider for <b>TASK</b> is found in the required components, the saved session and in the autostart applications, the default provider will be started.</dd>
</dl>
<p>Here is an example of a session definition:</p>

<pre>[GNOME Session]
Name=GNOME fallback
RequiredComponents=gnome-panel;metacity;gnome-settings-daemon;
RequiredProviders=notifications;
DefaultProvider-notifications=notification-daemon
</pre>
<p>The <b>.session</b> files are looked for in <b>$XDG_CONFIG_HOME/cinnamon-session/sessions</b>, <b>$XDG_CONFIG_DIRS/cinnamon-session/sessions</b> and <b>$XDG_DATA_DIRS/cinnamon-session/sessions</b>.</p> <h2>ENVIRONMENT</h2>
<p><i>cinnamon-session</i> sets several environment variables for the use of its child processes:</p>
<p><b>SESSION_MANAGER</b></p>
<dl> 
 
<dd>This variable is used by session-manager aware clients to contact cinnamon-session.</dd>
</dl>
<p><b>DISPLAY</b></p>
<dl> 
 
<dd>This variable is set to the X display being used by <i>cinnamon-session</i>. Note that if the <i>--display</i> option is used this might be different from the setting of the environment variable when cinnamon-session is invoked.</dd>
</dl> <h2>FILES</h2>
<p><b>$XDG_CONFIG_HOME/config/autostart</b> <b>$XDG_CONFIG_DIRS/config/autostart</b> <b>/usr/share/gnome/autostart</b></p>
<dl> 
 
<dd>The applications defined in those directories will be started on login. <i><a href="/docs/linux/man/1-cinnamon-settings/">cinnamon-settings</a>(1)</i> can be used to easily configure them.</dd>
</dl>
<p><b>$XDG_CONFIG_HOME/cinnamon-session/sessions</b> <b>$XDG_CONFIG_DIRS/cinnamon-session/sessions</b> <b>$XDG_DATA_DIRS/cinnamon-session/sessions</b></p>
<dl> 
 
<dd>These directories contain the <b>.session</b> files that can be used with the <i>--session</i> option.</dd>
</dl>
<p><b>$XDG_CONFIG_HOME/cinnamon-session/saved-session</b></p>
<dl> 
 
<dd>This directory contains the list of applications of the saved session.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cinnamon-settings/">cinnamon-settings</a>(1)</b> <b><a href="/docs/linux/man/1-cinnamon-session-quit/">cinnamon-session-quit</a>(1)</b></p>

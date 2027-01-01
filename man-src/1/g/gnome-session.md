---

title: "gnome-session(1)"
name: "gnome-session"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnome-session/"
description: "gnome-session – Start the GNOME desktop environment"
---

<p>gnome-session – Start the GNOME desktop environment</p> <h2>SYNOPSIS</h2>
<pre><code>gnome-session [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gnome-session</b> program starts up the GNOME desktop environment. This command is typically executed by your login manager (either GDM, SDDM, lightdm, or other). It will load either your saved session, or it will provide a default session for the user as defined by the system administrator (or the default GNOME installation on your system).</p>
<p>The default session is defined in gnome.session, a .desktop-like file that is looked for in $XDG_CONFIG_HOME/gnome-session/sessions, $XDG_CONFIG_DIRS/gnome-session/sessions and $XDG_DATA_DIRS/gnome-session/sessions.</p> <h2>OPTIONS</h2>
<p><b>--session</b>=SESSION</p>
<p>Use the applications defined in SESSION.session. If not specified, gnome.session will be used.</p>
<p><b>--debug</b></p>
<p>Enable debugging code.</p> <h2>SYSTEMD</h2>
<p><b>gnome-session</b> uses <b>systemd</b> for the bulk of its service management. <b>systemd</b> provides the two special targets for desktop integration: graphical-session.target and graphical-session-pre.target. These work across desktop environments, and should be used if possible. <b>gnome-session</b> provides the following additional GNOME-specific targets:</p>
<p>gnome-session.target</p>
<p>Generic unit that will be active throughout the session. Similar to graphical-session.target.</p>
<p>gnome-session-pre.target</p>
<p>Used for tasks that need to be done before session startup. Similar to graphical-session-pre.target.</p>
<p>gnome-session@SESSION.target</p>
<p>Main unit started for the session. <i>SESSION</i> is set according to the session that is passed in via <b>--session</b>.</p>
<p>gnome-session-basic-services.target</p>
<p>Special unit that lists basic services that are needed by any GNOME session built around <b>gnome-shell</b>. This allows for convenient reuse by kiosk sessions like the GDM login screen.</p>
<p>gnome-session-x11-services.target</p>
<p>Special unit started when X11 services are needed. Programs will need to use the special <i>GNOME_SETUP_DISPLAY</i> environment variable instead of <i>DISPLAY</i>.</p>
<p>Note that care must be taken to set appropriate <i>After=</i> rules. It is also strongly recommended to always do this in combination with <i>BindsTo=</i> or <i>PartOf=</i> on one of the core targets (e.g. graphical-session.target).</p>
<p>Units are required to set <i>CollectMode=inactive-or-failed</i>. In addition, it is strongly recommended to set <i>TimeoutStopSec=5</i> so that logout will not be delayed indefinitely in case the process does not stop properly.</p> <h2>SESSION DEFINITION</h2>
<p>Sessions are defined in .session files, that are using a .desktop-like format, with the following keys in the GNOME Session group:</p>
<p><i>Name</i></p>
<p>Name of the session. This can be localized.</p>
<p><i>Kiosk</i></p>
<p>Kiosk sessions are special single-purpose sessions that are built around starting some specific app. For instance, a kiosk session may run a full-screen web browser that's locked to a specific page. In GNOME, we use kiosk sessions for the login screen (where the app is the login screen UI) and the initial-setup first boot experience. When set to true, <b>gnome-session</b> will make no attempt to autostart any .desktop files, and will instead require that the session configures all required functionality via systemd.</p>
<p>Here is an example of a session definition:</p>
 <pre>[GNOME Session]
Name=GNOME</pre> <p>The .session files are loaded from $XDG_CONFIG_HOME/gnome-session/sessions, $XDG_CONFIG_DIRS/gnome-session/sessions and $XDG_DATA_DIRS/gnome-session/sessions.</p>
<p>Session definitions don't do anything on their own, and they need to be accompanied by <b>systemd</b> configuration to provide some functionality (i.e. launch services). The recommended way to do that is by hooking into one of the targets described above. For instance: when defining a session named foobar, you can create a systemd drop-in file in /etc/systemd/user/gnome-session@foobar.target.d/session.conf and define Requires= and Wants= dependencies to tell systemd what services it needs to start when launching this session.</p> <h2>FILES</h2> <pre>      $XDG_CONFIG_HOME/autostart
      $XDG_CONFIG_DIRS/autostart
      /usr/share/gnome/autostart
    </pre> <p>Applications defined via .desktop files in those directories will be started on login. Note that previous versions of <b>gnome-session</b> would launch services from here, but this is no longer the case. Services should now be configured via <b>systemd</b> unit files</p>
 <pre>      $XDG_CONFIG_HOME/gnome-session/sessions
      $XDG_CONFIG_DIRS/gnome-session/sessions
      $XDG_DATA_DIRS/gnome-session/sessions
    </pre> <p>These directories contain the .session files that can be used with the <b>--session</b> option.</p> <h2>BUGS</h2>
<p>If you find bugs in the <b>gnome-session</b> program, please report these on https://gitlab.gnome.org/GNOME/gnome-session/issues.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gnome-session-quit/">gnome-session-quit</a></b>(1)</p>

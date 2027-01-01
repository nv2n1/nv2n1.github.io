---
title: "portals.conf(5)"
name: "portals-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-portals-conf/"
description: "portals.conf – XDG desktop portal configuration"
---

<p>portals.conf - XDG desktop portal configuration</p> <h2>SYNOPSIS</h2>
<p>$XDG_CONFIG_HOME/xdg-desktop-portal/{*-}portals.conf</p><p>$XDG_CONFIG_DIRS/xdg-desktop-portal/{*-}portals.conf</p><p>/etc/xdg-desktop-portal/{*-}portals.conf</p><p>$XDG_DATA_HOME/xdg-desktop-portal/{*-}portals.conf</p><p>$XDG_DATA_DIRS/xdg-desktop-portal/{*-}portals.conf</p><p>/usr/share/xdg-desktop-portal/{*-}portals.conf</p><h2>DESCRIPTION</h2>
<p>xdg-desktop-portal uses a configuration file to determine which portal backend should be used to provide the implementation for the requested interface. This mechanism is very similar to the freedesktop.org specification for &quot;Association between MIME types and applications&quot; (mime-apps).</p>
<p>Desktop environments and OS vendors should provide a default configuration for their chosen portal backends in <b>/usr/share/xdg-desktop-portal/DESKTOP-portals.conf</b>, where <b>DESKTOP</b> is the desktop environment name as it would appear in the <b>XDG_CURRENT_DESKTOP</b> environment variable, after case-folding ASCII upper case to lower case. For example, KDE should provide <b>/usr/share/xdg-desktop-portal/kde-portals.conf</b>.</p>
<p>Users can override those defaults, or provide configuration for an otherwise unsupported desktop environment, by writing a file <b>~/.config/xdg-desktop-portal/portals.conf</b>. Users of more than one desktop environment can use desktop-specific filenames such as <b>kde-portals.conf</b> which will only be used in the appropriate desktop environment.</p>
<p>Similarly, system administrators can provide a default configuration for all users in <b>/etc/xdg-desktop-portal/DESKTOP-portals.conf</b> or <b>/etc/xdg-desktop-portal/portals.conf</b>.</p>
<p>The following locations are searched for configuration, highest precedence first:</p> <ul> <li><b>$XDG_CONFIG_HOME</b>, defaulting to <b>~/.config</b></li> <li>each directory in <b>$XDG_CONFIG_DIRS</b>, defaulting to <b>/etc/xdg</b></li> <li>the build-time <b>sysconfdir</b> for xdg-desktop-portal, usually <b>/etc</b></li> <li><b>$XDG_DATA_HOME</b>, defaulting to <b>~/.local/share</b> (searched only for consistency with other specifications, writing configuration here is not recommended)</li> <li>each directory in <b>$XDG_DATA_DIRS</b>, defaulting to <b>/usr/local/share:/usr/share</b></li> <li>the build-time <b>datadir</b> for xdg-desktop-portal, usually <b>/usr/share</b></li>
</ul><p>In each of those locations, for each desktop environment name listed in the <b>XDG_CURRENT_DESKTOP</b> environment variable, xdg-desktop-portal checks for <b>xdg-desktop-portal/DESKTOP-portals.conf</b>, where <b>DESKTOP</b> is the desktop environment name in lower-case. If a desktop-environment-specific configuration file is not found, a non-desktop-specific file <b>xdg-desktop-portal/portals.conf</b> will be read. For example, if <b>XDG_CURRENT_DESKTOP</b> is set to <b>Budgie:GNOME</b>, then xdg-desktop-portal will look for <b>xdg-desktop-portal/budgie-portals.conf</b>, <b>xdg-desktop-portal/gnome-portals.conf</b> and <b>xdg-desktop-portal/portals.conf</b> in that order.</p> <h3>FILE FORMAT</h3>
<p>The format of the portals configuration file is the same <b>.ini</b> format used by systemd unit files or application desktop files.</p>
<p><b>[preferred]</b></p> <p>The main configuration group for preferred portals.</p><p>The following keys can be present in the <b>preferred</b> group:</p>
<p><b>default</b> <i>(string)</i></p> <p>The default portal backend to use for every interface, unless the interface is listed explicitly.</p><p><b>org.freedesktop.impl.portal.*</b> <i>(string)</i></p> <p>One of the valid portal interface implementations exposed by xdg-desktop-portal.</p><p>Each key in the group contains a semi-colon separated list of portal backend implementation, to be searched for an implementation of the requested interface, in the same order as specified in the configuration file. Additionally, the special values <b>none</b> and <b>*</b> can be used:</p>
<p><b>none</b></p> <p>Do not provide a portal implementation for this interface.</p><p><b>*</b></p> <p>Use the first portal implementation found, in lexicographical order.</p><h3>EXAMPLE</h3> 
<pre>[preferred]
# Use xdg-desktop-portal-gtk for every portal interface...
default=gtk
# ... except for the ScreenCast interface
org.freedesktop.impl.portal.ScreenCast=gnome
</pre>
<h3>ENVIRONMENT</h3>
<p><b>XDG_CURRENT_DESKTOP</b></p> <p>A colon-separated list of desktop environments, most specific first, used to choose a desktop-specific portal configuration. The default is an empty list.</p><p><b>XDG_CONFIG_HOME</b></p> <p>The per-user <b>portals.conf</b> file is located in this directory. The default is <b>$HOME/.config</b>.</p><p><b>XDG_CONFIG_DIRS</b></p> <p>A colon-separated list of system configuration directories and secondary per-user configuration directories. The default is <b>/etc/xdg</b>.</p><p><b>XDG_DATA_HOME</b></p> <p>A per-user data directory, searched for consistency with other specifications. The default is <b>$HOME/.local/share</b>.</p><p><b>XDG_DATA_DIRS</b></p> <p>A colon-separated list of system data directories and secondary per-user data directories. The default is <b>/usr/local/share:/usr/share</b>.</p><h3>SEE ALSO</h3> <ul> <li>XDG Base Directory Specification &lt;https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html&gt;</li> <li>XDG Desktop Entry specification &lt;https://specifications.freedesktop.org/desktop-entry-spec/desktop-entry-spec-latest.html&gt;</li> <li>XDG Association between MIME type and applications specification &lt;https://specifications.freedesktop.org/mime-apps-spec/mime-apps-spec-latest.html&gt;</li>
</ul>

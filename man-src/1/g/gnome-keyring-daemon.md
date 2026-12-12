---

title: "gnome-keyring-daemon(1)"
name: "gnome-keyring-daemon"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnome-keyring-daemon/"
description: "gnome-keyring-daemon – The gnome-keyring daemon"
---

<p> gnome-keyring-daemon &#8211; The gnome-keyring daemon </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>gnome-keyring-daemon</code> [OPTION&#8230;]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>The <code>gnome-keyring-daemon</code> is a service that stores your passwords and secrets. It is normally started automatically when a user logs into a desktop session. </dd>
<p> The <code>gnome-keyring-daemon</code> implements the DBus Secret Service API, and you can use tools like <code>seahorse</code> or <code>secret-tool</code> to interact with it. </p>
<p> The daemon also implements a GnuPG and SSH agent both of which automatically load the user&#8217;s keys, and prompt for passwords when necessary. </p>
<p> The daemon will print out various environment variables which should be set in the user&#8217;s environment, in order to interact with the daemon.</p>
<h2>OPTIONS</h2>
<p> The various startup arguments below can be used: </p>
<p> <code>-c</code>, <code>--components=</code><i>ssh,secrets,pkcs11</i></p>
<dl>
<dd> Ask the daemon to only initialize certain components. Valid components are ssh, secrets, pkcs11. </dd>
<p> By default all components are initialized.</dl>
<p> <code>-C</code>, <code>--control-directory=</code><i>/path/to/directory</i></p>
<dl>
<dd> Use this directory for creating communication sockets. By default a temporary directory is automatically created.</dd></dl>
<p> <code>-d</code>, <code>--daemonize</code></p>
<dl>
<dd> Run as a real daemon, disconnected from the terminal.</dd></dl>
<p> <code>-f</code>, <code>--foreground</code></p>
<dl>
<dd> Run in the foreground, and do not fork or become a daemon.</dd></dl>
<p> <code>-l</code>, <code>--login</code></p>
<dl>
<dd> This argument tells the daemon it is being run by PAM. It reads all of stdin (including any newlines) as a login password and does not complete actual initialization. </dd>
<p> The daemon should later be initialized with a <code>gnome-keyring-daemon</code>&nbsp;<code>--start</code> invocation. </p>
<p> This option implies <code>--unlock</code>. It may not be used together with either the <code>--replace</code> or <code>--start</code> arguments.</dl>
<p> <code>-r</code>, <code>--replace</code></p>
<dl>
<dd> Try to replace a running keyring daemon, and assume its environment variables. A successful replacement depends on the GNOME_KEYRING_CONTROL environment variable being set by an earlier daemon. </dd>
<p> This option may not be used together with either the <code>--login</code> or <code>--start</code> arguments.</dl>
<p> <code>-s</code>, <code>--start</code></p>
<dl>
<dd> Connect to an already running daemon and initialize it. This is often used to complete initialization of a daemon that was started by PAM using the <code>--login</code> argument. </dd>
<p> This option may not be used together with either the <code>--login</code> or <code>--replace</code> arguments.</dl>
<p> <code>--unlock</code></p>
<dl>
<dd> Read a password from stdin, and use it to unlock the login keyring or create it if the login keyring does not exist.</dd></dl>
<p> <code>-V</code>, <code>--version</code></p>
<dl>
<dd> Print out the gnome-keyring version and then exit.</dd></dl>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show help options and exit.</dd></dl>
<h2>BUGS</h2>
<p> Please send bug reports to either the distribution bug tracker or the upstream bug tracker at m[blue]<code><a rel="nofollow" href="https://bugzilla.gnome.org/enter_bug.cgi?product=gnome-keyring">https://bugzilla.gnome.org/enter_bug.cgi?product=gnome-keyring</a></code>m[]</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-secret-tool/">secret-tool</a></code>(1), <code><a href="/docs/linux/man/1-seahorse/">seahorse</a></code>(1) </p>
<p> Further details available in the gnome-keyring online documentation at m[blue]<code><a rel="nofollow" href="https://wiki.gnome.org/GnomeKeyring">https://wiki.gnome.org/GnomeKeyring</a></code>m[] and in the secret-service online documentation at m[blue]<code><a rel="nofollow" href="http://standards.freedesktop.org/secret-service/">http://standards.freedesktop.org/secret-service/</a></code>m[] </p>

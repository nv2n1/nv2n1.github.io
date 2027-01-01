---

title: "gnome-keyring-daemon(1)"
name: "gnome-keyring-daemon"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnome-keyring-daemon/"
description: "gnome-keyring-daemon – The gnome-keyring daemon"
---

<p>gnome-keyring-daemon – The gnome-keyring daemon</p> <h2>SYNOPSIS</h2>
<pre><code>gnome-keyring-daemon [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gnome-keyring-daemon</b> is a service that stores your passwords and secrets. It is normally started automatically when a user logs into a desktop session.</p>
<p>The <b>gnome-keyring-daemon</b> implements the DBus Secret Service API, and you can use tools like <b>seahorse</b> or <b>secret-tool</b> to interact with it.</p>
<p>The daemon also implements a GnuPG and SSH agent both of which automatically load the user's keys, and prompt for passwords when necessary.</p>
<p>The daemon will print out various environment variables which should be set in the user's environment, in order to interact with the daemon.</p> <h2>OPTIONS</h2>
<p>The various startup arguments below can be used:</p>
<p><b>-c</b>, <b>--components=</b><b></b><i>ssh,secrets,pkcs11</i></p>
<p>Ask the daemon to only initialize certain components. Valid components are ssh, secrets, pkcs11.</p><p>By default all components are initialized.</p> <p><b>-C</b>, <b>--control-directory=</b><b></b><i>/path/to/directory</i></p>
<p>Use this directory for creating communication sockets. By default a temporary directory is automatically created.</p>
<p><b>-d</b>, <b>--daemonize</b></p>
<p>Run as a real daemon, disconnected from the terminal.</p>
<p><b>-f</b>, <b>--foreground</b></p>
<p>Run in the foreground, and do not fork or become a daemon.</p>
<p><b>-l</b>, <b>--login</b></p>
<p>This argument tells the daemon it is being run by PAM. It reads all of stdin (including any newlines) as a login password and does not complete actual initialization.</p><p>The daemon should later be initialized with a <b>gnome-keyring-daemon</b> <b>--start</b> invocation.</p>
<p>This option implies <b>--unlock</b>. It may not be used together with either the <b>--replace</b> or <b>--start</b> arguments.</p> <p><b>-r</b>, <b>--replace</b></p>
<p>Try to replace a running keyring daemon, and assume its environment variables. A successful replacement depends on the GNOME_KEYRING_CONTROL environment variable being set by an earlier daemon.</p><p>This option may not be used together with either the <b>--login</b> or <b>--start</b> arguments.</p> <p><b>-s</b>, <b>--start</b></p>
<p>Connect to an already running daemon and initialize it. This is often used to complete initialization of a daemon that was started by PAM using the <b>--login</b> argument.</p><p>This option may not be used together with either the <b>--login</b> or <b>--replace</b> arguments.</p> <p><b>--unlock</b></p>
<p>Read a password from stdin, and use it to unlock the login keyring or create it if the login keyring does not exist.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print out the gnome-keyring version and then exit.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution bug tracker or the upstream bug tracker at <b>https://gitlab.gnome.org/GNOME/gnome-keyring/-/issues/</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-secret-tool/">secret-tool</a></b>(1), <b><a href="/docs/linux/man/1-seahorse/">seahorse</a></b>(1)</p>
<p>Further details available in the gnome-keyring online documentation at <b>https://wiki.gnome.org/GnomeKeyring</b> and in the secret-service online documentation at <b>http://standards.freedesktop.org/secret-service/</b></p>

---

title: "gnome-session-inhibit(1)"
name: "gnome-session-inhibit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnome-session-inhibit/"
description: "gnome-session-inhibit – Inhibit gnome-session functionality"
---

<p>gnome-session-inhibit – Inhibit gnome-session functionality</p> <h2>SYNOPSIS</h2>
<pre><code>gnome-session-inhibit [OPTION...] [COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p><b>gnome-session-inhibit</b> can inhibit certain gnome-session functionality while executing the given COMMAND. To achieve this, it calls the Inhibit() method of the gnome-session D-Bus API and creates an inhibitor. The inhibitor is automatically removed when gnome-session-inhibit exits.</p>
<p>A typical use case is to prevent the session from going idle (and thus locking the screen) while a movie player is running.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Print help and exit</p>
<p><b>--version</b></p>
<p>Print version information and exit</p>
<p><b>--app-id</b> ID</p>
<p>The application id to use when calling the gnome-session Inhibit() method. If this option is not specified, &quot;unknown&quot; is used.</p>
<p><b>--reason</b> REASON</p>
<p>A human-readable reason to pass along when calling the gnome-session Inhibit() method. If this option is not specified, &quot;not specified&quot; is used.</p>
<p><b>--inhibit</b> ACTION</p>
<p>ACTION specifies the actions to inhibit. This option can be repeated to inhibit multiple actions. The possible values for an ACTION are: logout, switch-user, suspend, idle, automount. If this option is not specified, &quot;idle&quot; is assumed.</p>
<p><b>--inhibit-only</b></p>
<p>Do not launch COMMAND and wait forever instead</p>
<p><b>-l</b>, <b>--list</b></p>
<p>List the existing inhibitions and exit</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd-inhibit/">systemd-inhibit</a></b>(1)</p>

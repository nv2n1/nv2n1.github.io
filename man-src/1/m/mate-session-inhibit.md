---

title: "mate-session-inhibit(1)"
name: "mate-session-inhibit"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mate-session-inhibit/"
description: "mate-session-inhibit – inhibit mate-session functionality"
---

<p>mate-session-inhibit – inhibit mate-session functionality</p> <h2>SYNOPSIS</h2>
<pre><code>mate-session-inhibit [OPTION...] {COMMAND}</code></pre><h2>DESCRIPTION</h2>
<p><b>mate-session-inhibit</b> can inhibit certain mate-session functionality while executing the given COMMAND. To achieve this, it calls the Inhibit() method of the mate-session D-Bus API and creates an inhibitor. The inhibitor is automatically removed when mate-session-inhibit exits.</p>
<p>A typical use case is to prevent the session from going idle (and thus locking the screen) while a movie player is running.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>print help and exit</p>
<p><b>--version</b></p>
<p>print version information and exit</p>
<p><b>--app-id</b> ID</p>
<p>The application id to use when calling the mate-session Inhibit() method. If this option is not specified, &quot;unknown&quot; is used.</p>
<p><b>--reason</b> REASON</p>
<p>A human-readable reason to pass along when calling the mate-session Inhibit() method. If this option is not specified, &quot;not specified&quot; is used.</p>
<p><b>--inhibit</b> ARG</p>
<p>ARG specifies the things to inhibit, as a colon-separated list. The possible values are logout, switch-user, suspend, idle, automount. If this option is used more than once, the values are combined. If this option is not specified, &quot;idle&quot; is assumed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd-inhibit/">systemd-inhibit</a></b>(1)</p>

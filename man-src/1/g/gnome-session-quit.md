---

title: "gnome-session-quit(1)"
name: "gnome-session-quit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnome-session-quit/"
description: "gnome-session-quit – End the current GNOME session"
---

<p>gnome-session-quit – End the current GNOME session</p> <h2>SYNOPSIS</h2>
<pre><code>gnome-session-quit [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>gnome-session-quit</b> can be used to end a GNOME session.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Print help and exit</p>
<p><b>--logout</b></p>
<p>Prompt the user to confirm logout. This is the default behavior. Cannot be combined with <b>--power-off</b> or <b>--reboot</b>.</p>
<p><b>--power-off</b></p>
<p>Prompt the user to confirm system power off. Cannot be combined with <b>--logout</b> or <b>--reboot</b>.</p>
<p><b>--reboot</b></p>
<p>Prompt the user to confirm system reboot. Cannot be combined with <b>--logout</b> or <b>--power-off</b>.</p>
<p><b>--force</b></p>
<p>Ignore any inhibitors.</p>
<p><b>--no-prompt</b></p>
<p>End the session without user interaction. This only works with <b>--logout</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gnome-session/">gnome-session</a></b>(1)</p>

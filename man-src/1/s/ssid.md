---
title: "ssid(1)"
name: "ssid"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssid/"
description: "ssid – simple setsid"
---

<p>ssid – simple setsid</p>
 <h2>SYNOPSIS</h2>
<pre><code>ssid [-v] cmd [ args ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ssid</b> is an extremely simple setsid replacement. It executes any given command after first assuming the present session identity, and possibly after forking to get a correct process group.</p>
 <h2>OPTIONS</h2>
<p><b>ssid</b> only prints its version when fed with <b>-v</b>.</p>
 <h2>NOTES</h2>
<p>Like with all forking software, the shell interpreter might misplace a line feed when displaying output from the invoked command. This is a timing artefact.</p>
 <h2>SEE ALSO</h2>
<p><b>Homepage</b> &lt;<i>http://www.suckless.org/</i>&gt;</p>
 <h2>AUTHOR</h2>
<p>ssid was written by Anselm R. Garbe &lt;<i>garbeam@gmail.com</i>&gt;.</p>
<p>This manual page was written by Daniel Baumann &lt;<i>daniel@debian.org</i>&gt;, for the Debian project (but may be used by others).</p>

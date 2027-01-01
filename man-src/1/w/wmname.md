---
title: "wmname(1)"
name: "wmname"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmname/"
description: "wmname – prints/sets window manager name"
---

<p>wmname – prints/sets window manager name</p>
 <h2>SYNOPSIS</h2>
<pre><code>wmname [-v] [ WM_NAME ]</code></pre><h2>DESCRIPTION</h2>
<p><b>wmname</b> prints or sets the window manager name property of the root window, somewhat similar to how <b><a href="/docs/linux/man/1-hostname/">hostname</a></b>(1) acts for network identities. Without argument the EWMH name is recovered and printed.</p>
<p><b>wmname</b> is a nice utility to fix problems with JDK versions and other broken programs, which are assuming a reparenting window manager.</p>
 <h2>OPTIONS</h2>
<p><b>wmname</b> prints its version when fed with <b>-v</b>.</p>
 <h2>ENVIRONMENT</h2>
<p><b>wmname</b> uses DISPLAY to determine which display to act on.</p>
 <h2>SEE ALSO</h2>
<p><b>Homepage</b> &lt;<i>http://www.suckless.org/</i>&gt;</p>
 <h2>AUTHOR</h2>
<p>wmname was written by Anselm R. Garbe &lt;<i>garbeam@gmail.com</i>&gt;.</p>
<p>This manual page was written by Daniel Baumann &lt;<i>daniel@debian.org</i>&gt;, for the Debian project (but may be used by others).</p>

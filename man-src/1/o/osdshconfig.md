---
title: "osdshconfig(1)"
name: "osdshconfig"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osdshconfig/"
description: "osdshconfig – Create themefiles for osdsh"
---

<p>osdshconfig – Create themefiles for osdsh</p> <h2>SYNOPSIS</h2>
<pre><code>osdshconfig</code></pre><h2>DESCRIPTION</h2>
<p>This script loads a file containing commands of osdsh that change the look of it. You can then change the values and save this changes. You can preview your changes also. This is like a Theme-maker program, this way you can change the look of osdsh just running a script and you can have different scripts to match your preferences for each hour of the day or day of the week.</p>
<p>To load in the saved theme file, use <i>osdctl -S file.</i> You might want to add this command to your session script, right after <i>osdsh.</i></p>

 <h2>SEE ALSO</h2>
<p><b>osdsh</b>(1), <b>osdctl</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Joachim Breitner &lt;nomeata@debian.org&gt;, for the Debian project (but may be used by others).</p>

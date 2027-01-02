---
title: "fdutilsconfig(8)"
name: "fdutilsconfig"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fdutilsconfig/"
description: "fdutilsconfig – configure the suid bit of fdmount"
---

<p>fdutilsconfig – configure the suid bit of fdmount</p> <h2>SYNOPSIS</h2>
<pre><code>fdutilsconfig</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fdutilsconfig</b> script provides an interactive way to configure the suid bit of the <b>fdmount</b>(1) binary. It asks you some questions, give you a hint if needed, and enters your choice to <i>/etc/fdmount.conf</i> file.</p>
<p>When upgrading the Debian fdutils package, the suid bit information stored in <i>/etc/fdmount.conf</i> is used to tell the new fdmount binary to keep your old suid bit settings.</p>
<p>The script makes use of the <b>suidmanager</b> Debian package, if it is installed. If the script cannot find it, it manipulates the suid bit directly via `chmod u+s' command.</p> <h2>FILES</h2>
<p><b>fdutilsconfig</b> reads and writes the configuration from /etc/fdmount.conf. This file is usually created when the fdutils package is installed for the first time. Please don't edit /etc/fdmount.conf manually! Use <b>fdutilsconfig</b> instead.</p> <h2>NOTE</h2>
<p>This script was written exclusively for the Debian GNU/Linux distribution. It is not a part of the upstream fdutils sources.</p> <h2>AUTHORS</h2>
<p><b>fdutilsconfig</b> was adapted by Anthony Fok &lt;foka@debian.org&gt; from the <b>gnuplotconfig</b> script written by Tibor Simko &lt;simko@debian.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b>fdmount</b>(1), <b>suidregister</b>(8), <b>suidunregister</b>(8)</p>

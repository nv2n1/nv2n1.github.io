---
title: "plymouthd(8)"
name: "plymouthd"
section: "8"
letter: "p"
url: "/docs/linux/man/8-plymouthd/"
description: "plymouthd – The plymouth daemon"
---

<p>plymouthd – The plymouth daemon</p> <h2>SYNOPSIS</h2>
<pre><code>plymouthd [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>plymouthd</b> daemon is usually run out of the initrd. It does the heavy lifting of the plymouth system, logging the session and showing the splash screen.</p>
<p>The <b>plymouth</b> is used to send commands to plymouthd that control its behaviour.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--help</b></p>
<p>Show summary of options.</p>
<p><b>--attach-to-session</b></p>
<p>Redirect console messages from screen to log.</p>
<p><b>--no-daemon</b></p>
<p>Do not daemonize.</p>
<p><b>--debug</b></p>
<p>Output debugging information.</p>
<p><b>--debug-file=STRING</b></p>
<p>File to write debugging information to.</p>
<p><b>--mode=MODE</b></p>
<p>Set mode to either boot or shutdown.</p>
<p><b>--pid-file=STRING</b></p>
<p>Write the PID of the daemon to a file.</p>
<p><b>--kernel-command-line=STRING</b></p>
<p>Fake kernel commandline to use.</p>
<p><b>--tty=STRING</b></p>
<p>TTY to use instead of default.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-grub/">grub</a></b>(8), <b><a href="/docs/linux/man/8-plymouth/">plymouth</a></b>(8), <b><a href="/docs/linux/man/1-plymouth/">plymouth</a></b>(1), <b>http://www.freedesktop.org/wiki/Software/Plymouth</b></p>

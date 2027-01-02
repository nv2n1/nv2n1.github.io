---
title: "askpass-fifo(8)"
name: "askpass-fifo"
section: "8"
letter: "a"
url: "/docs/linux/man/8-askpass-fifo/"
description: "askpass-fifo – Mandos plugin to get a password from a FIFO."
---

<p>askpass-fifo – Mandos plugin to get a password from a FIFO.</p> <h2>SYNOPSIS</h2>
<pre><code>askpass-fifo</code></pre><h2>DESCRIPTION</h2>
<p>This program reads a password from a FIFO and outputs it to standard output.</p>
<p>This program is not very useful on its own. This program is really meant to run as a plugin in the Mandos client-side system, where it is used as a fallback and alternative to retrieving passwords from a Mandos server.</p>
<p>This program is meant to be imitate a feature of the <b>askpass</b> program, so that programs written to interface with it can keep working under the Mandos system.</p> <h2>OPTIONS</h2>
<p>This program takes no options.</p> <h2>EXIT STATUS</h2>
<p>If exit status is 0, the output from the program is the password as it was read. Otherwise, if exit status is other than 0, the program was interrupted or encountered an error, and any output so far could be corrupt and/or truncated, and should therefore be ignored.</p> <h2>FILES</h2>
<p>/lib/cryptsetup/passfifo</p>
<p>This is the FIFO where this program will read the password. If it does not exist, it will be created.</p> <h2>BUGS</h2>
<p>Please report bugs to the Mandos development mailing list: &lt;mandos-dev@recompile.se&gt; (subscription required). Note that this list is public. The developers can be reached privately at &lt;mandos@recompile.se&gt; (OpenPGP key fingerprint 153A 37F1 0BBA 0435 987F 2C4A 7223 2973 CA34 C2C4 for encrypted mail).</p> <h2>EXAMPLE</h2>
<p>Note that normally, this program will not be invoked directly, but instead started by the Mandos <b>plugin-runner</b>(8mandos).</p>
<p>This program takes no options.</p>
<p><b>askpass-fifo</b></p> <h2>SECURITY</h2>
<p>The only thing that could be considered worthy of note is this: This program is meant to be run by <b>plugin-runner</b>(8mandos), and will, when run standalone, outside, in a normal environment, immediately output on its standard output any presumably secret password it just received. Therefore, when running this program standalone (which should never normally be done), take care not to type in any real secret password by force of habit, since it would then immediately be shown as output.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-intro/">intro</a></b>(8mandos), <b><a href="/docs/linux/man/7-fifo/">fifo</a></b>(7), <b>plugin-runner</b>(8mandos)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008-2019 Teddy Hogeborn, Björn Påhlsson</p>

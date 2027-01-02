---
title: "usplash(8)"
name: "usplash"
section: "8"
letter: "u"
url: "/docs/linux/man/8-usplash/"
description: "usplash – Mandos plugin to use usplash to get a password."
---

<p>usplash – Mandos plugin to use usplash to get a password.</p> <h2>SYNOPSIS</h2>
<pre><code>usplash</code></pre><h2>DESCRIPTION</h2>
<p>This program prompts for a password using <b>usplash</b>(8) and outputs any given password to standard output. If no <b>usplash</b>(8) process can be found, this program will immediately exit with an exit code indicating failure.</p>
<p>This program is not very useful on its own. This program is really meant to run as a plugin in the Mandos client-side system, where it is used as a fallback and alternative to retrieving passwords from a Mandos server.</p>
<p>If this program is killed (presumably by <b>plugin-runner</b>(8mandos) because some other plugin provided the password), it cannot tell <b>usplash</b>(8) to abort requesting a password, because <b>usplash</b>(8) does not support this. Therefore, this program will then <i>kill</i> the running <b>usplash</b>(8) process and start a <i>new</i> one using the same command line arguments as the old one was using.</p> <h2>OPTIONS</h2>
<p>This program takes no options.</p> <h2>EXIT STATUS</h2>
<p>If exit status is 0, the output from the program is the password as it was read. Otherwise, if exit status is other than 0, the program was interrupted or encountered an error, and any output so far could be corrupt and/or truncated, and should therefore be ignored.</p> <h2>ENVIRONMENT</h2>
<p><b>cryptsource</b>, <b>crypttarget</b></p>
<p>If set, these environment variables will be assumed to contain the source device name and the target device mapper name, respectively, and will be shown as part of the prompt.</p><p>These variables will normally be inherited from <b>plugin-runner</b>(8mandos), which might have in turn inherited them from its calling process.</p>
<p>This behavior is meant to exactly mirror the behavior of <b>askpass</b>, the default password prompter.</p> <h2>FILES</h2>
<p>/dev/.initramfs/usplash_fifo</p>
<p>This is the FIFO to where this program will write the commands for <b>usplash</b>(8). See <b><a href="/docs/linux/man/7-fifo/">fifo</a></b>(7).</p>
<p>/dev/.initramfs/usplash_outfifo</p>
<p>This is the FIFO where this program will read the password from <b>usplash</b>(8). See <b><a href="/docs/linux/man/7-fifo/">fifo</a></b>(7).</p>
<p>/proc</p>
<p>To find the running <b>usplash</b>(8), this directory will be searched for numeric entries which will be assumed to be directories. In all those directories, the exe and cmdline entries will be used to determine the name of the running binary, effective user and group ID, and the command line arguments. See <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5).</p>
<p>/sbin/usplash</p>
<p>This is the name of the binary which will be searched for in the process list. See <b>usplash</b>(8).</p> <h2>BUGS</h2>
<p>Killing <b>usplash</b>(8) and starting a new one is ugly, but necessary as long as it does not support aborting a password request.</p>
<p>Please report bugs to the Mandos development mailing list: &lt;mandos-dev@recompile.se&gt; (subscription required). Note that this list is public. The developers can be reached privately at &lt;mandos@recompile.se&gt; (OpenPGP key fingerprint 153A 37F1 0BBA 0435 987F 2C4A 7223 2973 CA34 C2C4 for encrypted mail).</p> <h2>EXAMPLE</h2>
<p>Note that normally, this program will not be invoked directly, but instead started by the Mandos <b>plugin-runner</b>(8mandos).</p>
<p>This program takes no options.</p>
<p><b>usplash</b></p> <h2>SECURITY</h2>
<p>If this program is killed by a signal, it will kill the process ID which at the start of this program was determined to run <b>usplash</b>(8) as root (see also the section called “FILES”). There is a very slight risk that, in the time between those events, that process ID was freed and then taken up by another process; the wrong process would then be killed. Now, this program can only be killed by the user who started it; see <b>plugin-runner</b>(8mandos). This program should therefore be started by a completely separate non-privileged user, and no other programs should be allowed to run as that special user. This means that it is not recommended to use the user &quot;nobody&quot; to start this program, as other possibly less trusted programs could be running as &quot;nobody&quot;, and they would then be able to kill this program, triggering the killing of the process ID which may or may not be <b>usplash</b>(8).</p>
<p>The only other thing that could be considered worthy of note is this: This program is meant to be run by <b>plugin-runner</b>(8mandos), and will, when run standalone, outside, in a normal environment, immediately output on its standard output any presumably secret password it just received. Therefore, when running this program standalone (which should never normally be done), take care not to type in any real secret password by force of habit, since it would then immediately be shown as output.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-intro/">intro</a></b>(8mandos), <b><a href="/docs/linux/man/7-fifo/">fifo</a></b>(7), <b>plugin-runner</b>(8mandos), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b>usplash</b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008-2019 Teddy Hogeborn, Björn Påhlsson <br/>
</p>
<p>This manual page is part of Mandos.</p>
<p>Mandos is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>Mandos is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Mandos. If not, see <b>http://www.gnu.org/licenses/</b>.</p>

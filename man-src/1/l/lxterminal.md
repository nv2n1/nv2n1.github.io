---

title: "lxterminal(1)"
name: "lxterminal"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxterminal/"
description: "lxterminal – a lightweight terminal emulator based on GTK+ for the LXDE desktop."
---

<p>lxterminal – a lightweight terminal emulator based on GTK+ for the LXDE desktop.</p> <h2>SYNOPSIS</h2>
<pre><code>lxterminal [options...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>lxterminal</b> command.</p>
<p><b>lxterminal</b> is a program that provides a terminal emulator for the desktop, usually for LXDE.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p><b>-e </b><b></b><i>STRING</i> <b>--command=</b><b></b><i>STRING</i> <b>--command </b><b></b><i>STRING</i></p>
<p>This option specifies the program (and its command line arguments) to be run in the terminal. Except in the <b>--command=</b> form, this must be the last option on the command line.</p>
<p><b>--geometry=</b><b></b><i>CHARACTERS</i><b>x</b><b></b><i>LINES</i></p>
<p>Set the terminal's size in characters and lines.</p>
<p><b>-l</b> <b>--loginshell</b></p>
<p>Executes login shell.</p>
<p><b>--no-remote</b></p>
<p>Spawns an lxterminal window in a process that is separate from all other lxterminal windows. It ensures that environment variables are inherited from the launching process (such as the user's shell process).</p>
<p><b>-t </b><b></b><i>NAME[,NAME[,NAME[...]]]</i> <b>--title=</b><b></b><i>NAME[,NAME[,NAME[...]]]</i> <b>--tabs=</b><b></b><i>NAME[,NAME[,NAME[...]]]</i></p>
<p>Set the terminal's title. Use comma for multiple tabs.</p>
<p><b>--working-directory=</b><b></b><i>DIRECTORY</i></p>
<p>Set the terminal's working directory.</p>
<p><b>--profile=</b><b></b><i>NAME</i></p>
<p>If set, then all instances of lxterminal invoked in the same way will share a config file named lxterminal-NAME.conf.</p> <h2>AUTHOR</h2>
<p>This manual page was written by paulliu &lt;grandpaul@gmail.com&gt; for the Debian system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p> <h2>FILES</h2>
<p>The configuration file lxterminal.conf (or lxterminal-NAME.conf) can be found in ~/.config/lxterminal/.</p> <h2>AUTHOR</h2>
<p><b>Ying-Chun Liu</b></p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008 paulliu</p>

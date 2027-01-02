---
title: "run-one-until-success(1)"
name: "run-one-until-success"
section: "1"
letter: "r"
url: "/docs/linux/man/1-run-one-until-success/"
description: "run-one – run just one instance at a time of some command and unique set of arguments (useful for cronjobs, eg)"
---

<p>run-one – run just one instance at a time of some command and unique set of arguments (useful for cronjobs, eg)</p>
 <h2>SYNOPSIS</h2>
<p>run-one COMMAND [ARGS]</p><p>run-this-one COMMAND [ARGS]</p><p>run-one-constantly COMMAND [ARGS]</p><p>keep-one-running COMMAND [ARGS]</p><p>run-one-until-success COMMAND [ARGS]</p><p>run-one-until-failure COMMAND [ARGS]</p><h2>DESCRIPTION</h2>
<p><b>run-one</b> is a wrapper script that runs no more than one unique instance of some command with a unique set of arguments.</p>
<p>This is often useful with cronjobs, when you want no more than one copy running at a time.</p>
<p><b>run-this-one</b> is exactly like <b>run-one</b>, except that it will use <b><a href="/docs/linux/man/1-pgrep/">pgrep</a></b>(1) and <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1) to find and kill any running processes owned by the user and matching the target commands and arguments. Note that <b>run-this-one</b> will block while trying to kill matching processes, until all matching processes are dead.</p>
<p><b>run-one-constantly</b> operates exactly like <b>run-one</b> except that it respawns &quot;COMMAND [ARGS]&quot; any time COMMAND exits (zero or non-zero).</p>
<p><b>keep-one-running</b> is an alias for <b>run-one-constantly</b>.</p>
<p><b>run-one-until-success</b> operates exactly like <b>run-one-constantly</b> except that it respawns &quot;COMMAND [ARGS]&quot; until COMMAND exits successfully (ie, exits zero).</p>
<p><b>run-one-until-failure</b> operates exactly like <b>run-one-constantly</b> except that it respawns &quot;COMMAND [ARGS]&quot; until COMMAND exits with failure (ie, exits non-zero).</p>
 <h2>EXAMPLE</h2>
<p>In one shell:</p>
<p> <br/> $ run-one rsync -azP $HOME $USER@example.com:/srv/backup <br/> foouser/ <br/> foouser/.bash_history <br/> 40298 100% 37.13MB/s 0:00:00 (xfer#1, to-check=3509/3516) <br/> foouser/.viminfo <br/> 20352 100% 98.39kB/s 0:00:00 (xfer#3, to-check=3478/3516) <br/> ... <br/> sent 746228 bytes received 413059 bytes 36802.76 bytes/sec <br/> total size is 3732890955 speedup is 3219.99</p>
<p>In another shell, while the first is still running:</p>
<p> <br/> $ run-one rsync -azP $HOME $USER@example.com:/srv/backup <br/> $ echo $? <br/> 1</p>
<p>Another example... In one shell:</p>
<p> <br/> $ run-one top</p>
<p>In another shell:</p>
<p> <br/> $ run-one top <br/> $ echo $? <br/> 1 <br/> $ run-this-one top <br/> top - 17:15:36 up 1:43, 3 users, load average: 1.05, 1.04, 1.00 <br/> Tasks: 170 total, 1 running, 169 sleeping, 0 stopped, 0 zombie <br/> ...</p>
<p>And note that the process in the first shell was killed.</p>
<p>You might want to keep one ssh connection up and running all the time, with:</p>
<p> <br/> $ run-one-constantly ssh -N -C -L 3128:localhost:3128 -L 7778:localhost:7778 example.com &amp;</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flock/">flock</a></b>(1), <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b><a href="/docs/linux/man/1-pgrep/">pgrep</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>This manpage and the utility was written by Dustin Kirkland &lt;kirkland@ubuntu.com&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL, or on the web at <i>http://www.gnu.org/licenses/gpl.txt</i>.</p>

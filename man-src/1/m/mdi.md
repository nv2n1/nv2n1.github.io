---
title: "mdi(1)"
name: "mdi"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdi/"
description: "mdi – Send G-code commands from the terminal to the running LinuxCNC instance"
---

<p>mdi – Send G-code commands from the terminal to the running LinuxCNC instance</p> <h2>SYNOPSIS</h2>
<pre><code>mdi</code></pre><h2>DESCRIPTION</h2>
<p><b>mdi</b> sends G-code commands to LinuxCNC. The command starts an envirmonemt in which G-code commands are sent to the interpreter and machine feedback is displayed.</p>
 <h2>USAGE</h2><p> send a single command and exit <br/> mdi m2 s1400</p>
<p> <br/> interactive session <br/> $mdi <br/> MDI&gt; m3 s1000 <br/> MDI&gt; G0 X100 <br/> MDI&gt; ^Z <br/> $stopped</p>

 <h2>SEE ALSO</h2>
<p><b>LinuxCNC(1)</b></p>
<p>Much more information about LinuxCNC and HAL is available in the LinuxCNC and HAL User Manuals, found at /usr/share/doc/LinuxCNC/.</p>
 <h2>BUGS</h2>
<p>None known at this time.</p> <h2>AUTHOR</h2>
<p>This man page written by andypugh, as part of the LinuxCNC project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/LinuxCNC/linuxcnc/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 andypugh. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

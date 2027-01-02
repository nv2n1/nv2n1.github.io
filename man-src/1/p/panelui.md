---
title: "panelui(1)"
name: "panelui"
section: "1"
letter: "p"
url: "/docs/linux/man/1-panelui/"
description: "panelui – interface buttons to LinuxCNC or HAL"
---

<p>panelui – interface buttons to LinuxCNC or HAL</p> <h2>SYNOPSIS</h2>
<pre><code>panelui</code></pre><h2>DESCRIPTION</h2>
<p><b>panelui</b> is a non-realtime component to interface buttons to LinuxCNC or HAL. It decodes MESA 7I73 style key-scan codes and calls the appropriate routine. It gets input from a realtime component - sampler. Sampler gets it's input from either the MESA 7i73 or sim_matrix_kb component. Panelui is configurable using an INI style text file to define button types, HAL pin types, and/or commands.</p>
<p>Full documentation can be found in the HTML or PDF docs: http://linuxcnc.org/docs/html/gui/panelui.html</p>
 <h2>SEE ALSO</h2>
<p><b>LinuxCNC(1)</b></p>
<p>Much more information about LinuxCNC and HAL is available in the LinuxCNC and HAL User Manuals, found at /usr/share/doc/LinuxCNC/.</p>
 <h2>BUGS</h2>
<p>None known at this time.</p> <h2>AUTHOR</h2>
<p>This man page written by andypugh, as part of the LinuxCNC project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/LinuxCNC/linuxcnc/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 andypugh. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

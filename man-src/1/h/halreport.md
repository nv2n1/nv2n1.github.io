---
title: "halreport(1)"
name: "halreport"
section: "1"
letter: "h"
url: "/docs/linux/man/1-halreport/"
description: "halreport – creates a report on the status of the HAL"
---

<p>halreport – creates a report on the status of the HAL</p> <h2>SYNOPSIS</h2>
<pre><code>halreport [outfilename]</code></pre><h2>DESCRIPTION</h2>
<p><b>halreport</b></p>
<p> <br/> 1) supports components made by halcompile and numerous <br/> legacy components <br/> 2) Known unhandled components: <br/> at_pid -- naming conflicts with pid, seldom used <br/> boss_plc -- no manpage or docs (any users?) <br/> watchdog -- seldom used (no users in-tree) <br/> 3) deprecated/obsolete components <br/> counter <br/> supply</p>
<p> <br/> Identificaion of functions used according to pin name. <br/> Default handling works for components that: <br/> 1) use names=|count= (.comp components created with halcompile) <br/> 2) have a *single* function</p>
<p>Full docs:</p>

 <h2>SEE ALSO</h2>
<p><b>LinuxCNC(1)</b></p>
<p>Much more information about LinuxCNC and HAL is available in the LinuxCNC and HAL User Manuals, found at /usr/share/doc/LinuxCNC/.</p>
 <h2>BUGS</h2>
<p>None known at this time.</p> <h2>AUTHOR</h2>
<p>This man page written by andypugh, as part of the LinuxCNC project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/LinuxCNC/linuxcnc/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 andypugh. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

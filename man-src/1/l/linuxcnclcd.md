---
title: "linuxcnclcd(1)"
name: "linuxcnclcd"
section: "1"
letter: "l"
url: "/docs/linux/man/1-linuxcnclcd/"
description: "linuxcnclcd – LinuxCNC Graphical User Interface for LCD character display"
---

<p>linuxcnclcd – LinuxCNC Graphical User Interface for LCD character display</p> <h2>SYNOPSIS</h2>
<pre><code>linuxcnclcd -ini &lt;INI file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>linuxcnclcd</b> is one of the Graphical User Interfaces (GUI) for LinuxCNC It gets run by the runscript usually. Linuxcnclcd is designed to run on a 4 x 20 LCD character display. It is not clear if it has ever worked.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>INIFILE</b></dt> 
<dd>The ini file is the main piece of an LinuxCNC configuration. It is not the entire configuration; there are various other files that go with it (NML files, HAL files, TBL files, VAR files). It is, however, the most important one, because it is the file that holds the configuration together. It can adjust a lot of parameters itself, but it also tells <b>LinuxCNC</b> which other files to load and use.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>LinuxCNC(1)</b></p>
<p>Much more information about LinuxCNC and HAL is available in the LinuxCNC and HAL User Manuals, found at /usr/share/doc/LinuxCNC/.</p>
 <h2>BUGS</h2>
<p>None known at this time.</p> <h2>AUTHOR</h2>
<p>This man page written by andypugh, as part of the LinuxCNC project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/LinuxCNC/linuxcnc/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 andypugh. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

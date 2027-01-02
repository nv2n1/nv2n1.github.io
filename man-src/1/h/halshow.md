---
title: "halshow(1)"
name: "halshow"
section: "1"
letter: "h"
url: "/docs/linux/man/1-halshow/"
description: "halshow – Show HAL parameters, pins and signals"
---

<p>halshow – Show HAL parameters, pins and signals</p> <h2>SYNOPSIS</h2>
<pre><code>halshow [Options] [watchfile]</code></pre><h2>OPTIONS</h2><p> --help (help) <br/> --fformat format_string_for_float <br/> --iformat format_string_for_int <br/> --noprefs don't use preference file to save settings</p>
<p>For format see <a href="https://www.tcl.tk/man/tcl8.6.11/TclCmd/format.html">https://www.tcl.tk/man/tcl8.6.11/TclCmd/format.html</a></p>
<p>Example: &quot;%.5f&quot; displays a float with 5 digits right of the decimal point</p> <h2>DESCRIPTION</h2>
<p><b>halshow</b> creates a GUI interface to view and interact with a running HAL session. It is documented in the PDF and HTML docs much more completely than is possible in a manpage: <a href="http://linuxcnc.org/docs/html/hal/halshow.html">http://linuxcnc.org/docs/html/hal/halshow.html</a></p>
 <h2>SEE ALSO</h2>
<p><b>LinuxCNC(1)</b></p>
<p>Much more information about LinuxCNC and HAL is available in the LinuxCNC and HAL User Manuals, found at /usr/share/doc/LinuxCNC/.</p>
 <h2>HISTORY</h2>
<dl> 
<dt>LinuxCNC 2.9:</dt> 
<dd>- Added buttons for pin/parameter/signal manipulation <br/> - Added menu entries for setting update interval, adding manually <br/> - Added right-click menu for copy, set, unlink pin and remove from view  </dd>
</dl> <h2>BUGS</h2>
<p>None known at this time.</p> <h2>AUTHOR</h2>
<p>Raymond E. Henry</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/LinuxCNC/linuxcnc/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 andypugh. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

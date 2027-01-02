---
title: "timelimit.netpipes(1)"
name: "timelimit-netpipes"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timelimit-netpipes/"
description: "timelimit.netpipes – limit execution time of foreground tasks"
---

<p>timelimit.netpipes – limit execution time of foreground tasks</p>
<p>netpipes 4.2</p>
 <h2>SYNOPSIS</h2>
<pre><code>timelimit.netpipes [ -v ] [ -nokill ] time command args</code></pre><h2>DESCRIPTION</h2>
<p><b>timelimit.netpipes</b> is used to limit the amount of foreground wallclock time a process consumes. Once the time limit expires, <b>timelimit.netpipes</b> will kill the process, unless <b>-nokill</b> had been specified.</p>
<p><b>-v</b> adds some diagnostic messages.</p>
 <h2>EXAMPLES</h2>
<pre>remote$  timelimit.netpipes 5m faucet 3000 --out cat time-sensitive-info</pre>
 <h2>SEE ALSO</h2>
<p><b>netpipes</b>(1)</p>
 <h2>BUGS</h2>
<p>Find 'em. Send 'em in. I'll teach them to gnaw on my code!</p>
 <h2>CREDITS</h2>
<p>Francis Liu &lt;fxl@pulse.itd.uts.edu.au&gt; suggested that I modify timelimit so that it doesn't SEGV when invoked with no arguments.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-1998 Robert Forsman</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
 <h2>AUTHOR</h2>
<p>Robert Forsman <br/> thoth@purplefrog.com <br/> Purple Frog Software <br/> http://web.purplefrog.com/~thoth/</p>

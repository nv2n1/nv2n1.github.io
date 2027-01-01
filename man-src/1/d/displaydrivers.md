---
title: "displaydrivers(1)"
name: "displaydrivers"
section: "1"
letter: "d"
url: "/docs/linux/man/1-displaydrivers/"
description: "displaydrivers"
---

<h2>Display drivers</h2>
<p>The current command line rendering mechanism is direct rendering into a file. The driver is selected by setting the GRASS_RENDER_IMMEDIATE variable or by running <i>d.mon</i> module.</p>
<p><b>List of available display drivers:</b></p> <ul> <li>Cairo driver</li> <li>PNG driver</li> <li>PS driver (Postscript)</li> <li>HTMLMAP driver</li>
</ul> <h2>NOTES</h2> <h3>GRASS_RENDER_COMMAND</h3>
<p>If environmental variable GRASS_RENDER_COMMAND is defined, rendering is redirected by display library to the given external command defined by this variable. Currently only Python scripts are supported.</p>
<p>Lets start with simple example of Python script called <i>render.py</i>: <br/>
</p>
<pre>#!/usr/bin/env python3
import os
import sys
import grass.script as gs
from grass.script import task as gtask
os.environ[’GRASS_RENDER_IMMEDIATE’] = ’default’
os.environ[’GRASS_RENDER_FILE’] = ’output.png’
cmd, dcmd = gtask.cmdstring_to_tuple(sys.argv[1])
gs.run_command(’d.text’, text=&quot;Test of GRASS_RENDER_COMMAND redirection&quot;)
os.environ[’GRASS_RENDER_FILE_READ’] = ’TRUE’
gs.run_command(cmd, **dcmd)
</pre><p>After defining GRASS_RENDER_COMMAND variable (example for Bash):
</p><pre>export GRASS_RENDER_COMMAND=render.py
</pre><p>Display GRASS modules like <i>d.rast</i> or <i>d.vect</i> will be executed by <i>render.py</i> program. For example the command
</p><pre>d.vect roadsmajor
</pre><p>produces output PNG file <i>output.png</i> which will contain rendered features from vector map <i>roadsmajor</i> and sample text <i>&quot;Test of</i> <i>GRASS_RENDER_COMMAND redirection&quot;</i>.</p><h2>SEE ALSO</h2>
<p><i></i> <i>d.mon,</i> <i>variables</i> <i></i></p> <h2>SOURCE CODE</h2>
<p>Available at: Display drivers source code (history)</p>
<p>Accessed: Friday May 08 10:38:23 2026</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

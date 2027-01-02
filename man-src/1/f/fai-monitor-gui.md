---
title: "fai-monitor-gui(1)"
name: "fai-monitor-gui"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fai-monitor-gui/"
description: "fai-monitor-gui – fai monitor daemon, graphical interface"
---

<p>fai-monitor-gui – fai monitor daemon, graphical interface</p> <h2>SYNOPSIS</h2>
<pre><code>fai-monitor-gui FILE</code></pre><h2>DESCRIPTION</h2>
<p><b>fai-monitor-gui</b> Read fai-monitor(8) messages from FILE and create a graphical table using PerlTk. Normally you call it this way:</p>
<p>fai-monitor | fai-monitor-gui -</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s </b></dt> 
<dd>Use smaller icons to get more machines listed inside a window.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i>fai-monitor</i>(8)</dt> 

</dl>
<p>This program is part of FAI (Fully Automatic Installation). See the FAI manual for more information on how to use fai-monitor. The FAI homepage is https://fai-project.org.</p> <h2>AUTHOR</h2>
<p>Thomas Lange &lt;lange@cs.uni-koeln.de&gt;</p>

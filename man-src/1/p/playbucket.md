---
title: "playbucket(1)"
name: "playbucket"
section: "1"
letter: "p"
url: "/docs/linux/man/1-playbucket/"
description: "playbucket – plays the bucket corresponding to the specified file"
---

<p>playbucket – plays the bucket corresponding to the specified file</p> <h2>SYNOPSIS</h2>
<pre><code>playbucket [-audio servername] [-volume 0-100] filename</code></pre><h2>DESCRIPTION</h2>
<p>The <i>playbucket</i> program plays the bucket corresponding to the specified file. If no corresponding bucket exits, <i>playbucket</i> will create one. <i>playbucket</i> sets its close down mode to <b>AuCloseDownRetainPermanent</b> so the bucket is retained.</p> <h2>OPTIONS</h2>
<p>The following options may be used with <i>playbucket</i>:</p>
<dl> 
<dt><b>-audio</b> <i>servername</i></dt> 
<dd>This option specifies the audio server to which <i>playbucket</i> should connect.</dd> 
<dt><b>-volume</b> <i>0-100</i></dt> 
<dd>This option specifies the volume at which the data should be played as a percentage of the maximum possible volume. The default is 100 percent.</dd>
</dl> <h2>SEE ALSO</h2>
<p>nas(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1994 Network Computing Devices, Inc.</p> <h2>AUTHOR</h2>
<p>Greg Renda, Network Computing Devices, Inc.</p>

---
title: "lirc-make-devinput(1)"
name: "lirc-make-devinput"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lirc-make-devinput/"
description: "lirc-make-devinput – create a devinput.lircd.conf for the local site."
---

<p>lirc-make-devinput – create a devinput.lircd.conf for the local site.</p> <h2>SYNOPSIS</h2>
<pre><code>lirc-make-devinput [input.h]</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><b>input.h</b></dt> 
<dd>Header file parsed to create the configuration file.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>Reads the system header files and creates a devinput.lircd.conf which matches the local system (i. e., the local kernel). It normally requires that the kernel-headers package is installed.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PYTHON</dt> 
<dd>Python interpreter, defaults to <i>python</i></dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/usr/include/linux/input-event-codes.h</dt> 
<dd>Default system header file</dd> 
<dt>/usr/include/linux/input.h</dt> 
<dd>Alternative file used on older kernels.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>The documentation for <b>lirc</b> is maintained as html pages. They are located under html/ in the documentation directory.</p>

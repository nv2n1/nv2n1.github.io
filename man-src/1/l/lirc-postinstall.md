---
title: "lirc-postinstall(1)"
name: "lirc-postinstall"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lirc-postinstall/"
description: "lirc-postinstall – lirc postinstall configuration"
---

<p>lirc-postinstall – lirc postinstall configuration</p> <h2>SYNOPSIS</h2>
<pre><code>lirc-postinstall &lt;config.py&gt;</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><b>config.py</b></dt> 
<dd>Normally, the lirc config.py file typically installed in /usr/share/lirc/python-pkg/lirc/config.py. This file contains the lirc installation paths.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>lirc-postinstall</b> performs various tasks which must be done either on the target system and/or using the final installation paths. Generated data includes driver table and external plugins documentation.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt>PYTHON</dt> 
<dd>Python interpreter, defaults to <i>python3</i></dd> 
<dt>DESTDIR</dt> 
<dd>Common prefix for all installation paths, typically as given to <i>make install</i>.  </dd>
</dl> <h2>NOTES</h2>
<p>This script patches some files with absolute configuration paths. As a consequence, the installed package cannot be relocated to another location after running <b>lirc-postinstall</b>.</p>

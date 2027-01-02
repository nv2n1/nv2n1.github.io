---
title: "fai-debconf(1)"
name: "fai-debconf"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fai-debconf/"
description: "fai-debconf – set debconf values using classes"
---

<p>fai-debconf – set debconf values using classes</p> <h2>SYNOPSIS</h2>
<pre><code>fai-debconf [OPTION] DIRECTORY</code></pre><h2>DESCRIPTION</h2>
<p>This command is only called internally by FAI and not directly by the user.</p>
<p>fai-debconf reads files in DIRECTORY which are also a defined class. If the name of the class is a directory, all files in the directory are read. The files must have the format of <a href="/docs/linux/man/1-debconf-get-selections/">debconf-get-selections</a>(1). All the input is used to call <a href="/docs/linux/man/1-debconf-set-selections/">debconf-set-selections</a>(1). This is done in the chroot environment if the variable $ROOTCMD is set. After setting the debconf values, <a href="/docs/linux/man/8-dpkg-reconfigure/">dpkg-reconfigure</a>(8) is called for every installed package and for which some debconf data was set.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show help, version and summary of options.</dd> 
<dt><b>-s</b></dt> 
<dd>Skip reconfiguration of packages. Only set values in debconf database.</dd> 
<dt><b>-v</b></dt> 
<dd>Create verbose output.</dd> 
<dt><b>-d</b></dt> 
<dd>Add additional debugging output. Implies the -v option.</dd> 
<dt><b>-f</b></dt> 
<dd>Run dpkg-reconfigure for all packages FAI has information on, not only for those whose database entries were modified.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-debconf-get-selections/">debconf-get-selections</a></b>(1), <b><a href="/docs/linux/man/1-debconf-set-selections/">debconf-set-selections</a></b>(1), <b><a href="/docs/linux/man/8-dpkg-reconfigure/">dpkg-reconfigure</a></b>(8)</p>
<p>This program is part of FAI (Fully Automatic Installation). The FAI homepage is http://fai-project.org.</p>
 <h2>AUTHOR</h2>
<p>Written by Thomas Lange &lt;lange@cs.uni-koeln.de&gt;</p>

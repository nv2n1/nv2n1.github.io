---

title: "shtool-mkdir(1)"
name: "shtool-mkdir"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-mkdir/"
description: "shtool-mkdir – GNU shtool mkdir(1) style command"
---

<p>shtool-mkdir – GNU shtool <a href="/docs/linux/man/1-mkdir/">mkdir</a>(1) style command</p> <h2>SYNOPSIS</h2>
<pre><code>shtool mkdir [-t|--trace] [-f|--force] [-p|--parents] [-m|--mode mode] [-o|--owner owner] [-g|--group group] dir [dir ...]</code></pre><h2>DESCRIPTION</h2>
<p>This is a <b><a href="/docs/linux/man/1-mkdir/">mkdir</a></b>(1) style command with additional options and the ability to be smart if the directory already exists which is important for installation procedures.</p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-t</b>, <b>--trace</b></dt> 
<dd>Shows the actually involved shell commands.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Forced continuation and no complaints if directory already exists. Default is to terminate with error.</dd> 
<dt><b>-p</b>, <b>--parents</b></dt> 
<dd>Automatic parent directory creation. Default is to only create the last directory in the path and fail if parents are missing.</dd> 
<dt><b>-m</b>, <b>--mode</b> <i>mode</i></dt> 
<dd>The directory mode applied to the directory, see <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1). Omitting mode skips this step and leaves the operating system default which is usually based on <b><a href="/docs/linux/man/1-umask/">umask</a></b>(1). Some directory modes require superuser privileges to be set. Default is to stick with operating system defaults.</dd> 
<dt><b>-o</b>, <b>--owner</b> <i>owner</i></dt> 
<dd>The directory owner name or id applied to the directory, see <b><a href="/docs/linux/man/1-chown/">chown</a></b>(1). This option requires superuser privileges to execute. Default is to skip this step and leave the operating system default which is usually based on the executing uid or the parent setuid directory.</dd> 
<dt><b>-g</b>, <b>--group</b> <i>group</i></dt> 
<dd>The directory group name or id applied to the directory, see <b><a href="/docs/linux/man/1-chgrp/">chgrp</a></b>(1). This option requires superuser privileges to execute to the fullest extend, otherwise the choice of <i>group</i> is limited on most operating systems. Default is to skip this step and leave the operating system default which is usually based on the executing gid or the parent setgid directory.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #   Makefile
 install:
     shtool mkdir -f -p -m 755 $(bindir)
     shtool mkdir -f -p -m 755 $(mandir)/man1
      :
</pre> <h2>HISTORY</h2>
<p>The <b>GNU shtool</b> <b>mkdir</b> command was originally written for Public Domain by Noah Friedman and later revised by Ralf S. Engelschall &lt;rse@engelschall.com&gt; in 1999 for inclusion into <b>GNU shtool</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1), <b><a href="/docs/linux/man/1-mkdir/">mkdir</a></b>(1).</p>

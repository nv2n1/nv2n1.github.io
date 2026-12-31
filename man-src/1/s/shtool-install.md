---

title: "shtool-install(1)"
name: "shtool-install"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-install/"
description: "shtool-install – GNU shtool install(1) command"
---

<p>shtool-install – GNU shtool <a href="/docs/linux/man/1-install/">install</a>(1) command</p> <h2>SYNOPSIS</h2>
<pre><code>shtool install [-v|--verbose] [-t|--trace] [-d|--mkdir] [-c|--copy] [-C|--compare-copy] [-s|--strip] [-m|--mode mode] [-o|--owner owner] [-g|--group group] [-e|--exec sed-cmd] file [file ...] path</code></pre><h2>DESCRIPTION</h2>
<p>This command installs a one or more <i>file</i>s to a given target <i>path</i> providing all important options of the BSD <b><a href="/docs/linux/man/1-install/">install</a></b>(1) command. The trick is that the functionality is provided in a portable way.</p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display some processing information.</dd> 
<dt><b>-t</b>, <b>--trace</b></dt> 
<dd>Enable the output of the essential shell commands which are executed.</dd> 
<dt><b>-d</b>, <b>--mkdir</b></dt> 
<dd>To maximize BSD compatibility, the BSD &quot;<b>shtool</b> &quot;install -d&quot;&quot; usage is internally mapped to the &quot;<b>shtool</b> &quot;mkdir -f -p -m 755&quot;&quot; command.</dd> 
<dt><b>-c</b>, <b>--copy</b></dt> 
<dd>Copy the <i>file</i> to the target <i>path</i>. Default is to move.</dd> 
<dt><b>-C</b>, <b>--compare-copy</b></dt> 
<dd>Same as <b>-c</b> except if the destination file already exists and is identical to the source file, no installation is done and the target remains untouched.</dd> 
<dt><b>-s</b>, <b>--strip</b></dt> 
<dd>This option strips program executables during the installation, see <b><a href="/docs/linux/man/1-strip/">strip</a></b>(1). Default is to install verbatim.</dd> 
<dt><b>-m</b>, <b>--mode</b> <i>mode</i></dt> 
<dd>The file mode applied to the target, see <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1). Setting mode to &quot;&quot;-&quot;&quot; skips this step and leaves the operating system default which is usually based on <b><a href="/docs/linux/man/1-umask/">umask</a></b>(1). Some file modes require superuser privileges to be set. Default is 0755.</dd> 
<dt><b>-o</b>, <b>--owner</b> <i>owner</i></dt> 
<dd>The file owner name or id applied to the target, see <b><a href="/docs/linux/man/1-chown/">chown</a></b>(1). This option requires superuser privileges to execute. Default is to skip this step and leave the operating system default which is usually based on the executing uid or the parent setuid directory.</dd> 
<dt><b>-g</b>, <b>--group</b> <i>group</i></dt> 
<dd>The file group name or id applied to the target, see <b><a href="/docs/linux/man/1-chgrp/">chgrp</a></b>(1). This option requires superuser privileges to execute to the fullest extend, otherwise the choice of <i>group</i> is limited on most operating systems. Default is to skip this step and leave the operating system default which is usually based on the executing gid or the parent setgid directory.</dd> 
<dt><b>-e</b>, <b>--exec</b> <i>sed-cmd</i></dt> 
<dd>This option can be used one or multiple times to apply one or more <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1) commands to the file contents during installation.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #   Makefile
 install:
      :
     shtool install -c -s -m 4755 foo $(bindir)/
     shtool install -c -m 644 foo.man $(mandir)/man1/foo.1
     shtool install -c -m 644 -e &quot;s/@p@/$prefix/g&quot; foo.conf $(etcdir)/
</pre> <h2>HISTORY</h2>
<p>The <b>GNU shtool</b> <b>install</b> command was originally written by Ralf S. Engelschall &lt;rse@engelschall.com&gt; in 1997 for <b>GNU shtool</b>. It was prompted by portability issues in the installation procedures of <b>OSSP</b> libraries.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1), <b><a href="/docs/linux/man/1-umask/">umask</a></b>(1), <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1), <b><a href="/docs/linux/man/1-chown/">chown</a></b>(1), <b><a href="/docs/linux/man/1-chgrp/">chgrp</a></b>(1), <b><a href="/docs/linux/man/1-strip/">strip</a></b>(1), <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1).</p>

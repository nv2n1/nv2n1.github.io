---

title: "shtool-mkshadow(1)"
name: "shtool-mkshadow"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-mkshadow/"
description: "shtool-mkshadow – GNU shtool create shadow tree using symlinks"
---

<p>shtool-mkshadow – GNU shtool create shadow tree using symlinks</p> <h2>SYNOPSIS</h2>
<pre><code>shtool mkshadow [-v|--verbose] [-t|--trace] [-a|--all] src-dir dst-dir</code></pre><h2>DESCRIPTION</h2>
<p>This command creates a shadow tree of <i>src-dir</i> under <i>dst-dir</i> by recreating the directory hierarchy of <i>src-dir</i> under <i>dst-dir</i> and by creating the files of <i>src-dir</i> by linking them into the corresponding directories under <i>dst-dir</i> via symbolic links. When <i>src-dir</i> can be reached via relative paths from <i>dst-dir</i>, relative symbolic links are used, too. This high-level functionality is originally designed for developers to create copies of source trees.</p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display some processing information.</dd> 
<dt><b>-t</b>, <b>--trace</b></dt> 
<dd>Enable the output of the essential shell commands which are executed.</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Really shadow all files and directories in <i>src-dir</i>. Default is to skip CVS related files and directories, backup files, object files, etc.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #   shell script
 shtool mkshadow -v -a . /tmp/shadow
</pre> <h2>HISTORY</h2>
<p>The <b>GNU shtool</b> <b>mkshadow</b> command was originally written by Ralf S. Engelschall &lt;rse@engelschall.com&gt; in 1998 for <b>Apache</b>. It was later revised and taken over into <b>GNU shtool</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1), <b><a href="/docs/linux/man/1-ln/">ln</a></b>(1).</p>

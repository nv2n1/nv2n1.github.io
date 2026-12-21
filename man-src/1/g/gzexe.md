---

title: "gzexe(1)"
name: "gzexe"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gzexe/"
description: "gzexe – compress executable files in place"
---

<p>gzexe – compress executable files in place</p> <h2>SYNOPSIS</h2>
<pre><code>gzexe name ...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gzexe</b> utility allows you to compress executables in place and have them automatically uncompress and execute when you run them (at a penalty in performance). For example if you execute ``gzexe /usr/bin/gdb'' it will create the following two files:</p>
<pre>    -rwxr-xr-x  1 root root 1026675 Jun  7 13:53 /usr/bin/gdb
    -rwxr-xr-x  1 root root 2304524 May 30 13:02 /usr/bin/gdb~</pre>
<p>/usr/bin/gdb~ is the original file and /usr/bin/gdb is the self-uncompressing executable file. You can remove /usr/bin/gdb~ once you are sure that /usr/bin/gdb works properly.</p>
<p>This utility is most useful on systems with very small disks.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Decompress the given executables instead of compressing them.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-znew/">znew</a></b>(1), <b><a href="/docs/linux/man/1-zmore/">zmore</a></b>(1), <b><a href="/docs/linux/man/1-zcmp/">zcmp</a></b>(1), <b><a href="/docs/linux/man/1-zforce/">zforce</a></b>(1)</p> <h2>CAVEATS</h2>
<p>The compressed executable is a shell script. This may create some security holes. In particular, the compressed executable relies on the PATH environment variable to find <b>gzip</b> and some standard utilities (<b>basename</b>, <b>chmod</b>, <b>ln</b>, <b>mkdir</b>, <b>mktemp</b>, <b>rm</b>, <b>sleep</b>, and <b>tail</b>).</p> <h2>BUGS</h2>
<p>The <b>gzexe</b> command attempts to retain the original file attributes on the compressed executable, but you may have to fix them manually in some cases, using <b>chmod</b> or <b>chown</b>.</p>

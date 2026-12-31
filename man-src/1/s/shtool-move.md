---

title: "shtool-move(1)"
name: "shtool-move"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-move/"
description: "shtool-move – GNU shtool enhanced mv(1) replacement"
---

<p>shtool-move – GNU shtool enhanced <a href="/docs/linux/man/1-mv/">mv</a>(1) replacement</p> <h2>SYNOPSIS</h2>
<pre><code>shtool move [-v|--verbose] [-t|--trace] [-e|--expand] [-p|--preserve] src-file dst-file</code></pre><h2>DESCRIPTION</h2>
<p>This is a <b><a href="/docs/linux/man/1-mv/">mv</a></b>(1) style command enhanced with the ability to rename multiple files in a single operation and the ability to detect and not touch existing equal destinations files, thus preserving timestamps.</p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display some processing information.</dd> 
<dt><b>-t</b>, <b>--trace</b></dt> 
<dd>Enable the output of the essential shell commands which are executed.</dd> 
<dt><b>-e</b>, <b>--expand</b></dt> 
<dd>Expand asterisk in <i>src</i> to be used as &quot;&quot;%&quot;<i>n</i>&quot; (where <i>n</i> is 1,2,...) in <i>dst-file</i>. This is useful for renaming multiple files at once.</dd> 
<dt><b>-p</b>, <b>--preserve</b></dt> 
<dd>Detect <i>src-file</i> and <i>dst-file</i> having equal content and not touch existing destination files, thus perserving timestamps. This is useful for applications that monitor timestamps, i.e. suppress make(1L) repeating actions for unchanged files.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #   shell script
 shtool move -v -e '*.txt' %1.asc
 #   Makefile
 scanner.c: scanner.l
     lex scanner.l
     shtool move -t -p lex.yy.c scanner.c
</pre> <h2>HISTORY</h2>
<p>The <b>GNU shtool</b> <b>move</b> command was originally written by Ralf S. Engelschall &lt;rse@engelschall.com&gt; in 1999 for <b>GNU shtool</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1), <b><a href="/docs/linux/man/1-mv/">mv</a></b>(1), <b><a href="/docs/linux/man/1-make/">make</a></b>(1).</p>

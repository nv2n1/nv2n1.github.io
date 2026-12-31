---

title: "shtool-mkln(1)"
name: "shtool-mkln"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-mkln/"
description: "shtool-mkln – GNU shtool enhanced ln(1) replacement"
---

<p>shtool-mkln – GNU shtool enhanced <a href="/docs/linux/man/1-ln/">ln</a>(1) replacement</p> <h2>SYNOPSIS</h2>
<pre><code>shtool mkln [-t|--trace] [-f|--force] [-s|--symbolic] src-path [src-path ...] dst-path</code></pre><h2>DESCRIPTION</h2>
<p>This is a <b><a href="/docs/linux/man/1-ln/">ln</a></b>(1) style command. It is enhanced to provide automatic calculation and usage of relative links with the shortest possible path, if possible. Usually if <i>src-path</i> and <i>dst-path</i> are not absolute paths or at least they share a common prefix except the root directory (``&quot;/&quot;''). When more than one <i>src-path</i> is specified, all of them are linked into <i>dst-path</i>.</p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-t</b>, <b>--trace</b></dt> 
<dd>Enable the output of the essential shell commands which are executed.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force the creation of the link even if it exists. Default is to fail with error.</dd> 
<dt><b>-s</b>, <b>--symbolic</b></dt> 
<dd>Create a symbolic link instead of a hard-link.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #   shell script
 shtool mkln -s foo/bar baz/quux
</pre> <h2>HISTORY</h2>
<p>The <b>GNU shtool</b> <b>fixperm</b> command was originally written by Ralf S. Engelschall &lt;rse@engelschall.com&gt; in 1998 for <i>ePerl</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1), <b><a href="/docs/linux/man/1-ln/">ln</a></b>(1).</p>

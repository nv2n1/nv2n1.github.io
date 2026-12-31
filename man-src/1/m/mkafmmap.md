---

title: "mkafmmap(1)"
name: "mkafmmap"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkafmmap/"
description: "mkafmmap – creates font map for AFM files"
---

<p>mkafmmap – creates font map for AFM files</p> <h2>SYNOPSIS</h2>
<pre><code>mkafmmap [options] files...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mkafmmap</b> command will generate a font map file reading all the AFM files given in the command line. By default it will write the map to a file named <b>font.map</b>, a different filename can be specified with the <b>--output-file</b> options. Using '<b>-</b>' will make the program write the map to <b>stdout</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-p, --output-file=NAME</b></dt> 
<dd>Print output to file NAME.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-enscript/">enscript</a></b>(1), <b><a href="/docs/linux/man/1-states/">states</a></b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Lucas Wall &lt;kthulhu@usa.net&gt;, for the Debian project (but may be used by others).</p>

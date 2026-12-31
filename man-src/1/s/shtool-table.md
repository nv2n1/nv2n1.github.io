---

title: "shtool-table(1)"
name: "shtool-table"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-table/"
description: "shtool-table – GNU shtool pretty-print a field-separated list"
---

<p>shtool-table – GNU shtool pretty-print a field-separated list</p> <h2>SYNOPSIS</h2>
<pre><code>shtool table [-F|--field-sep sep] [-w|--width width] [-c|--columns cols] [-s|--strip strip] strsepstr...</code></pre><h2>DESCRIPTION</h2>
<p>This pretty-prints a list of strings as a table.</p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-F</b>, <b>--field-sep</b> <i>sep</i></dt> 
<dd>Separate columns using <i>sep</i>. Default is &quot;:&quot;.</dd> 
<dt><b>-w</b>, <b>--width</b> <i>width</i></dt> 
<dd>Width of each column. Default is 15 characters.</dd> 
<dt><b>-c</b>, <b>--columns</b> <i>cols</i></dt> 
<dd>Number of columns. Default is 3.</dd> 
<dt><b>-s</b>, <b>--strip</b> <i>strip</i></dt> 
<dd>Strip off any characters past <i>strip</i>. Default is 79.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #   shell script
 shtool table -F , -w 5 -c 4 &quot;1,2,3,4,5,6,7,8,9,10,11,12&quot;
</pre> <h2>HISTORY</h2>
<p>The <b>GNU shtool</b> <b>table</b> command was originally written by Ralf S. Engelschall &lt;rse@engelschall.com&gt; in 1999 for <b>GNU shtool</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1), <b><a href="/docs/linux/man/1-tr/">tr</a></b>(1), <b><a href="/docs/linux/man/1-fmt/">fmt</a></b>(1), <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b><a href="/docs/linux/man/1-awk/">awk</a></b>(1), <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1).</p>

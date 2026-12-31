---

title: "shtool-mdate(1)"
name: "shtool-mdate"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-mdate/"
description: "shtool-mdate – GNU shtool pretty-print last modification time"
---

<p>shtool-mdate – GNU shtool pretty-print last modification time</p> <h2>SYNOPSIS</h2>
<pre><code>shtool mdate [-n|--newline] [-z|--zero] [-s|--shorten] [-d|--digits] [-f|--field-sep str] [-o|--order spec] path</code></pre><h2>DESCRIPTION</h2>
<p>This command pretty-prints the last modification time of a given file or directory <i>path</i>, while still allowing one to specify the format of the date to display.</p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-n</b>, <b>--newline</b></dt> 
<dd>By default, output is written to <i>stdout</i> followed by a &quot;newline&quot; (ASCII character 0x0a). If option <b>-n</b> is used, this newline character is omitted.</dd> 
<dt><b>-z</b>, <b>--zero</b></dt> 
<dd>Pads numeric day and numeric month with a leading zero. Default is to have variable width.</dd> 
<dt><b>-s</b>, <b>--shorten</b></dt> 
<dd>Shortens the name of the month to a english three character abbreviation. Default is full english name. This option is silently ignored when combined with <b>-d</b>.</dd> 
<dt><b>-d</b>, <b>--digits</b></dt> 
<dd>Use digits for month. Default is to use a english name.</dd> 
<dt><b>-f</b>, <b>--field-sep</b> <i>str</i></dt> 
<dd>Field separator string between the day month year tripple. Default is a single space character.</dd> 
<dt><b>-o</b>, <b>--order</b> <i>spec</i></dt> 
<dd>Specifies order of the day month year elements within the tripple. Each element represented as a single character out of ``&quot;d&quot;'', ``&quot;m&quot;'' and ``&quot;y&quot;''. The default for <i>spec</i> is ``&quot;dmy&quot;''.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #   shell script
 shtool mdate -n /
 shtool mdate -f '/' -z -d -o ymd foo.txt
 shtool mdate -f '-' -s foo.txt
</pre> <h2>HISTORY</h2>
<p>The <b>GNU shtool</b> <b>mdate</b> command was originally written by Ulrich Drepper in 1995 and revised by Ralf S. Engelschall &lt;rse@engelschall.com&gt; in 1998 for inclusion into <b>GNU shtool</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1), <b><a href="/docs/linux/man/1-date/">date</a></b>(1), <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1).</p>

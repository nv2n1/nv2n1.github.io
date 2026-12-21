---

title: "man-recode(1)"
name: "man-recode"
section: "1"
letter: "m"
url: "/docs/linux/man/1-man-recode/"
description: "man-recode – convert manual pages to another encoding"
---

<p>man-recode – convert manual pages to another encoding</p> <h2>SYNOPSIS</h2>
<pre><code>man-recode -t to-code
    {--suffix=suffix|--in-place} [-dqhV]
    [filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>man-recode</b> converts multiple manual pages from one encoding to another, guessing the appropriate input encoding for each one. It is useful when permanently recoding pages written in legacy character sets, or in build systems that need to recode a set of pages to a single common encoding (usually UTF-8) for installation. When converting many manual pages, this program is much faster than running <b>man --recode</b> or <b>manconv</b> on each page.</p>
<p>If an encoding declaration is found on the first line of a manual page, then that declaration is used as the input encoding for that page. Failing that, the input encoding is guessed based on the file name.</p>
<p>Encoding declarations have the following form:</p>
 <pre>'\&quot; -*- coding: UTF-8 -*-</pre> <p>or (if manual page preprocessors are also to be declared):</p>
 <pre>'\&quot; t -*- coding: ISO-8859-1 -*-</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b> <i>encoding</i>, <b>--to-code=</b><i>encoding</i></dt> 
<dd>Convert manual pages to <i>encoding</i>.</dd> 
<dt><b>--suffix=</b><i>suffix</i></dt> 
<dd>Form each output file name by appending <i>suffix</i> to the input file name, after removing any compression extension.</dd> 
<dt><b>--in-place</b></dt> 
<dd>Overwrite each input file with the output, after removing any compression extension.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not issue error messages when the page cannot be converted.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Print debugging information.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-iconv/">iconv</a></i>(1), <i><a href="/docs/linux/man/1-man/">man</a></i>(1), <i><a href="/docs/linux/man/1-manconv/">manconv</a></i>(1)</p> <h2>BUGS</h2>
<p>https://gitlab.com/man-db/man-db/-/issues <br/> https://savannah.nongnu.org/bugs/?group=man-db</p> <h2>AUTHOR</h2>
<pre>Colin Watson (cjwatson@debian.org).</pre>

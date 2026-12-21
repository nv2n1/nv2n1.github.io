---

title: "manconv(1)"
name: "manconv"
section: "1"
letter: "m"
url: "/docs/linux/man/1-manconv/"
description: "manconv – convert manual page from one encoding to another"
---

<p>manconv – convert manual page from one encoding to another</p> <h2>SYNOPSIS</h2>
<pre><code>manconv -f [from-code[:from-code...]]
    -t to-code [-dqhV] [filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>manconv</b> converts a manual page from one encoding to another, like <b>iconv</b>. Unlike <b>iconv</b>, it can try multiple possible input encodings in sequence. This is useful for manual pages installed in directories without an explicit encoding declaration, since they may be in UTF-8 or in a legacy character set.</p>
<p>If an encoding declaration is found on the first line of the manual page, that declaration overrides any input encodings specified on <b>manconv</b>'s command line. Encoding declarations have the following form:</p>
 <pre>'\&quot; -*- coding: UTF-8 -*-</pre> <p>or (if manual page preprocessors are also to be declared):</p>
 <pre>'\&quot; t -*- coding: ISO-8859-1 -*-</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>encodings</i>, <b>--from-code</b> <i>encodings</i></dt> 
<dd>Try each of <i>encodings</i> (a colon-separated list) in sequence as the input encoding. The default is to guess likely input encodings based on the file name.</dd> 
<dt><b>-t</b> <i>encoding</i>, <b>--to-code</b> <i>encoding</i></dt> 
<dd>Convert the manual page to <i>encoding</i>.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not issue error messages when the page cannot be converted.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Print debugging information.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-iconv/">iconv</a></i>(1), <i><a href="/docs/linux/man/1-man/">man</a></i>(1), <i><a href="/docs/linux/man/1-man-recode/">man-recode</a></i>(1)</p> <h2>AUTHOR</h2>
<pre>Colin Watson (cjwatson@debian.org).</pre> <h2>BUGS</h2>
<p>https://gitlab.com/man-db/man-db/-/issues <br/> https://savannah.nongnu.org/bugs/?group=man-db</p>

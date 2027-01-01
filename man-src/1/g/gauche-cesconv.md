---
title: "gauche-cesconv(1)"
name: "gauche-cesconv"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gauche-cesconv/"
description: "gauche-cesconv – convert text from one character encoding scheme to another"
---

<p>gauche-cesconv – convert text from one character encoding scheme to another</p> <h2>SYNOPSIS</h2>
<pre><code>gauche-cesconv [-h] [-f encoding] [-t encoding] [-o outfile] [infile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gauche-cesconv</b> command is a program to convert text from one character encoding scheme (CES) to another, using Gauche's character conversion module. Hence the supported character sets are the same as Gauche's. See the info document of Gauche for more details.</p>
<p>There are other commands that provide the same functionality and more, such as <a href="/docs/linux/man/1-iconv/">iconv</a>(1) or <a href="/docs/linux/man/1-nkf/">nkf</a>(1), but they are not universally available by default. This command is provided for Gauche's external packages to ease the installation and configuration process; for those packages, it is certain that gauche-cesconv is available, so they don't need to check availability of iconv etc.</p>
<p>When <i>infile</i> is omitted, the text is read from standard input.</p> <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--from-code=</b><b></b><i>encoding</i></p>
<p>Selects input encoding. Can be ´*JP´ to guess the character encoding from japanese text, among either ISO2022-JP(-1,2,3), EUCJP, SHIFT_JIS or UTF-8. If omitted, gauche´s native CES is used.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show summary of options.</p>
<p><b>-o</b>, <b>--output=</b><b></b><i>outfile</i></p>
<p>Place output in file <i>outfile</i>. If omitted the converted text is written to standard output.</p>
<p><b>-t</b>, <b>--to-code=</b><b></b><i>encoding</i></p>
<p>Selects output encoding. (see also <b>--from-code</b>)</p> <h2>DIAGNOSTICS</h2>
<p><b>gauche-cesconv</b> exits with status 0 on success.</p> <h2>SEE ALSO</h2>
<p><b>gauche-package</b>(1), <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1)</p>
<p>The program will be documented fully by the Gauche Developers´ Reference available via the <b><a href="/docs/linux/man/1-info/">info</a></b>(1) system.</p> <h2>AUTHORS</h2>
<p><b>Shiro Kawai</b> &lt;shiro@acm.org&gt;</p>

<dl> 
 
<dd>Author.</dd>
</dl>
<p><b>Jens Thiele</b> &lt;karme@karme.de&gt;</p>

<dl> 
 
<dd>Wrote this manpage for the Debian system.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2010 Jens Thiele <br/>
</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>

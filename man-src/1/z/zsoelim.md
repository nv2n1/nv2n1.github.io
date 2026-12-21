---

title: "zsoelim(1)"
name: "zsoelim"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zsoelim/"
description: "zsoelim – satisfy .so requests in roff input"
---

<p>zsoelim – satisfy .so requests in roff input</p> <h2>SYNOPSIS</h2>
<pre><code>zsoelim [-CVh] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>zsoelim</b> parses <i>file</i> arguments, or if none are specified, its standard input for lines of the form:</p>
<p><b>.so</b> &lt;<i>filename</i>&gt;</p>
<p>These requests are replaced by the contents of the <i>filename</i> specified. If the request cannot be met, <b>zsoelim</b> looks for <i>filename.ext</i> where <i>.ext</i> can be one of <b>.gz</b>, <b>.Z</b> or <b>.z</b>. Other extension types may be supported depending upon compile time options. If the request can be met by a compressed file, this file is decompressed using an appropriate decompressor and its output is used to satisfy the request.</p>
<p>Traditionally, <b>soelim</b> programs were used to allow roff preprocessors to be able to preprocess the files referred to by the requests. This particular version was written to circumvent problems created by support for compressed manual pages.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b>, <b>--compatible</b></dt> 
<dd>This flag is available for compatibility with other <b>soelim</b> programs. Its use is to enable .so requests followed by something other than whitespace. As this is already the default behaviour, it is ignored.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-groff/">groff</a></b>(1), <b><a href="/docs/linux/man/1-man/">man</a></b>(1), <b><a href="/docs/linux/man/1-nroff/">nroff</a></b>(1), <b><a href="/docs/linux/man/1-troff/">troff</a></b>(1)</p> <h2>AUTHOR</h2>
<pre>Wilf. (G.Wilford@ee.surrey.ac.uk).
Fabrizio Polacco (fpolacco@debian.org).
Colin Watson (cjwatson@debian.org).</pre> <h2>BUGS</h2>
<p>https://gitlab.com/man-db/man-db/-/issues <br/> https://savannah.nongnu.org/bugs/?group=man-db</p>

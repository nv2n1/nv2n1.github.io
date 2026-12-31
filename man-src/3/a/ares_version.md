---

title: "ares_version(3)"
name: "ares_version"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_version/"
description: "ares_version – Get the version number of the library"
---

<p>ares_version – Get the version number of the library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
const char *ares_version(int *version)</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/3-ares_version/">ares_version</a>(3)</b> function gets the library version as a string and optionally as an integer stored in the <i>version</i> argument. If you pass a NULL, no integer is attempted to be returned.</p>
<p>The integer is built up as 24bit number, with 8 separate bits used for major number, minor number and patch number. This makes a version string such as 1.2.3 will be returned as the hexadecimal number 0x010203 (decimal 66051).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_init/">ares_init</a></b>(3), <b><a href="/docs/linux/man/3-ares_library_init/">ares_library_init</a></b>(3)</p>

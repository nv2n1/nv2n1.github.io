---
title: "nettle-lfib-stream(1)"
name: "nettle-lfib-stream"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nettle-lfib-stream/"
description: "nettle-lfib-stream – pseudorandom generator"
---

<p>nettle-lfib-stream – pseudorandom generator</p> <h2>SYNOPSIS</h2>
<pre><code>nettle-lfib-stream [seed]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>nettle-lfib-stream</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>nettle-lfib-stream</b> outputs a sequence of pseudorandom (non-cryptographic) bytes, using Knuth's lagged fibonacci generator, optionally using the integer <i>seed</i> as the seed. If no seed is given, <b><a href="/docs/linux/man/2-time/">time</a></b>(2) is used.</p>
<p><b>Warning:</b> The stream is useful for testing, but should not be used to generate cryptographic keys or anything else that needs real randomness.</p> <h2>SEE ALSO</h2>
<p>http://en.wikipedia.org/wiki/Lagged_Fibonacci_generator</p> <h2>AUTHOR</h2>
<p>This manual page was written by Magnus Holmgren &lt;holmgren@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007 Magnus Holmgren.</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>

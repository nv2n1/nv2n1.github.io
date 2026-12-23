---

title: "run-with-aspell(1)"
name: "run-with-aspell"
section: "1"
letter: "r"
url: "/docs/linux/man/1-run-with-aspell/"
description: "run-with-aspell – script to help use GNU Aspell as an ispell replacement"
---

<p>run-with-aspell – script to help use GNU Aspell as an ispell replacement</p> <h2>SYNOPSIS</h2>
<pre><code>run-with-aspell &lt;command&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The recommended way to use <b>Aspell</b> as a replacement for <b>Ispell</b> is to change the <b>Ispell</b> command from within the program being used. If that is not possible, the <b>run-with-aspell</b> script may be used instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>&lt;command&gt;</b></dt> 
<dd>is the name of the program with any optional arguments.</dd>
</dl>
<p>The old method of mapping ispell to Aspell is discouraged because it can create compatibility problems with programs that actually require ispell such as ispell's own scripts.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-aspell/">aspell</a></b>(1), <b><a href="/docs/linux/man/1-aspell-import/">aspell-import</a></b>(1), <b><a href="/docs/linux/man/1-word-list-compress/">word-list-compress</a></b>(1)</p>
<p>Aspell is fully documented in its Texinfo manual. See the `<b>aspell</b>' entry in <b>info</b> for more complete documentation.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Sudhakar Chandrasekharan &lt;thaths@netscape.com&gt; and Brian Nelson &lt;pyro@debian.org&gt;.</p>

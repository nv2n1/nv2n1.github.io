---
title: "hauptgericht(6)"
name: "hauptgericht"
section: "6"
letter: "h"
url: "/docs/linux/man/6-hauptgericht/"
description: "spruch – print a random German adage regeln – print a random German peasant's maxim"
---

<p>spruch – print a random German adage <br/> regeln - print a random German peasant's maxim</p> <h2>SYNOPSIS</h2>
<pre><code>spruch [-x] [-aefilosw] [-n length] [ -m pattern] [[n%] file/dir/all]
regeln [-iw] [ -m pattern]</code></pre><h2>DESCRIPTION</h2>
<p>The scripts call <b>fortune (6)</b> with</p>
<dl> 
<dt><b>spruch</b></dt> 
<dd>a German adage database</dd> 
<dt><b>regeln</b></dt> 
<dd>database of funny German peasant's maxims,</dd> 
<dt>if your locale settings point to <b>'de'</b> or <b>'de_DE'</b> . Otherwise <b>fortune (6)</b> is called with the default database. By using <i>-x</i> option you can enforce German cookies independent from the locale settings.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>fortune.en</b>(6), <b><a href="/docs/linux/man/1-locale/">locale</a></b>(1).</p> <h2>AUTHOR</h2>
<p><b>spruch</b> was written by Andreas Tille &lt;tille@debian.org&gt;.</p>
<p>This manual page was created by Roland Rosenfeld &lt;roland@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>

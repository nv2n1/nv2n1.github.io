---
title: "popbugs(1)"
name: "popbugs"
section: "1"
letter: "p"
url: "/docs/linux/man/1-popbugs/"
description: "popbugs – find RC bugs in packages you commonly use"
---

<p>popbugs – find RC bugs in packages you commonly use</p> <h2>SYNOPSIS</h2>
<pre><code>popbugs [options] [popularity-contest log]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>popbugs</b> program fetches the list of release critical bugs from the Debian bug tracking system on the internet. It correlates the bug log with the <b>popularity-contest</b> data from your system to obtain a list of release critical bugs in packages, which are commonly used on your system. Normally this list is displayed in a web browser. Helping to resolve these bugs is a good idea, if you want to see your favourite programs in the next stable release of Debian.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Show a very short usage message.</dd> 
<dt><b>-o</b><i>outputfile</i></dt> 
 
<dt><b>--output=</b><i>outputfile</i></dt> 
<dd>Place the output in <i>outputfile</i> instead of displaying it in a browser.</dd> 
<dt><b>-d</b></dt> 
 
<dt><b>--debug</b></dt> 
<dd>Output debugging information.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rc-alert/">rc-alert</a></b>(1), <b><a href="/docs/linux/man/8-popularity-contest/">popularity-contest</a></b>(8)</p> <h2>AUTHOR</h2>
<p>The <b>popbugs</b> program is copyright © 2001 Matt Zimmerman &lt;mdz@debian.org&gt;. This manual page is copyright © 2004 Jochen Voß &lt;voss@debian.org&gt;.</p>

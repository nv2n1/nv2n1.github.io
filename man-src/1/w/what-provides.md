---
title: "what-provides(1)"
name: "what-provides"
section: "1"
letter: "w"
url: "/docs/linux/man/1-what-provides/"
description: "what-provides – determine what package provides a binary in your path"
---

<p>what-provides – determine what package provides a binary in your path</p>
 <h2>SYNOPSIS</h2>
<pre><code>what-provides SOME_BINARY [SOME_OTHER_BINARY ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>what-provides</b>(1) is a simple program that determines what package provides a specified binary that is in your path.</p>
<p>It's a simple alias for <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1) -S $(<b><a href="/docs/linux/man/1-which/">which</a></b>(1) &quot;$i&quot;).</p>
 <h2>EXAMPLE</h2><p> $ what-provides cat <br/> coreutils: /bin/cat</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1), <b><a href="/docs/linux/man/1-which/">which</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>This manpage and the utility was written by Dustin Kirkland &lt;kirkland@ubuntu.com&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL, or on the web at <i>http://www.gnu.org/licenses/gpl.txt</i>.</p>

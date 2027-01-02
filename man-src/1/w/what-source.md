---
title: "what-source(1)"
name: "what-source"
section: "1"
letter: "w"
url: "/docs/linux/man/1-what-source/"
description: "what-source – determine what source package provides some binary package"
---

<p>what-source – determine what source package provides some binary package</p>
 <h2>SYNOPSIS</h2>
<pre><code>what-source SOME_BINARY_PACKAGE</code></pre><h2>DESCRIPTION</h2>
<p><b>what-source</b>(1) is a simple program that determines what source package provides some binary package</p>
<p>It's a simple wrapper for '<b>apt-cache</b>(1) show | grep'.</p>
 <h2>EXAMPLE</h2><p> $ what-source sl <br/> universe</p>
 <h2>SEE ALSO</h2>
<p><b>apt-cache</b>(1)</p>
 <h2>AUTHOR</h2>
<p>This manpage and the utility was written by Dustin Kirkland &lt;kirkland@ubuntu.com&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL, or on the web at <i>http://www.gnu.org/licenses/gpl.txt</i>.</p>

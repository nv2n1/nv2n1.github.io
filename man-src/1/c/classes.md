---
title: "classes(1)"
name: "classes"
section: "1"
letter: "c"
url: "/docs/linux/man/1-classes/"
description: "classes – GNUstep Base ABI compliance checker"
---

<p>classes – GNUstep Base ABI compliance checker</p>
 <h2>SYNOPSIS</h2>
<pre><code>classes</code></pre><h2>DESCRIPTION</h2>
<p>This program is intended for checking ABI compliance between different GNUstep Base releases. It is run without arguments, and produces a <i>NewClasses.plist</i> file, containing a dictionary with all of the classes and their class/instance methods. This file should be renamed to <i>OldClasses.plist</i> and <b>classes</b> will compare the results when it is run with the newer version of the library.</p>
 <h2>OPTIONS</h2>
<p><b>classes</b> does not support any command-line options except the standard GNUstep ones.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gnustep/">GNUstep</a></b>(7).</p> <h2>AUTHORS</h2>
<p><b>classes</b> was written by Richard Frith-Macdonald &lt;rfm@gnu.org&gt;.</p>
<p>This manual page was written by Yavor Doganov &lt;yavor@gnu.org&gt; for the Debian distribution because the original program does not have one.</p> <h2>COPYING</h2>
<p>© 2025 Free Software Foundation, Inc.</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>

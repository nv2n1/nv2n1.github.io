---
title: "pcpg(1)"
name: "pcpg"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcpg/"
description: "pcpg – parse an Xcode project to determine missing classes"
---

<p>pcpg – parse an Xcode project to determine missing classes</p> <h2>SYNOPSIS</h2>
<pre><code>pcpg project.pbxproj</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>pcpg</b> command.</p>
<p><b>pcpg</b> parses an existing Xcode project and determines the missing classes in the XCode framework. It should be used whenever <b>buildtool</b> (or more precisely, the XCode framework it relies upon) fails to recognize something that is parsed.</p>
 <h2>OPTIONS</h2>
<p>The argument passed to <b>pcpg</b> must be an Xcode project file (not a directory).</p>
 <h2>SEE ALSO</h2>
<p><b>buildtool</b>(1), <b><a href="/docs/linux/man/7-gnustep/">GNUstep</a></b>(7).</p> <h2>AUTHORS</h2>
<p><b>pcpg</b> was written by Gregory Casamento &lt;greg.casamento@gmail.com&gt;.</p>
<p>This manual page was added by Yavor Doganov &lt;yavor@gnu.org&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2025 Free Software Foundation, Inc.</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>

---
title: "pc2xc(1)"
name: "pc2xc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pc2xc/"
description: "pc2xc – convert ProjectBuilder/ProjectCenter projects to Xcode"
---

<p>pc2xc – convert ProjectBuilder/ProjectCenter projects to Xcode</p> <h2>SYNOPSIS</h2>
<pre><code>pc2xc input output</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>pc2xc</b> command.</p>
<p><b>pc2xc</b> parses an existing ProjectBuilder or ProjectCenter project and converts it to an Xcode project.</p>
 <h2>OPTIONS</h2>
<p>Both options are mandatory.</p>
<dl> 
<dt><b>input</b></dt> 
<dd>Must be a ProjectBuilder <i>PB.project</i> file or a ProjectCenter <i>.pcproj</i> directory containing a <i>PC.project</i> file.</dd> 
<dt><b>output</b></dt> 
<dd>Must be the Xcode project directory without the <i>.xcodeproj</i> suffix.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>buildtool</b>(1), <b><a href="/docs/linux/man/7-gnustep/">GNUstep</a></b>(7).</p> <h2>AUTHORS</h2>
<p><b>pc2xc</b> was written by Gregory Casamento &lt;greg.casamento@gmail.com&gt;.</p>
<p>This manual page was added by Yavor Doganov &lt;yavor@gnu.org&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2025 Free Software Foundation, Inc.</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>

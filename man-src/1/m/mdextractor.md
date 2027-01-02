---
title: "mdextractor(1)"
name: "mdextractor"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdextractor/"
description: "MDFinder – GNUstep Finder application"
---

<p>MDFinder – GNUstep Finder application</p> <h2>SYNOPSIS</h2>
<pre><code>MDFinder</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>MDFinder</b> GNUstep application.</p>
<p><b>MDFinder</b> is a an application to search items already indexed by the GWMetadata desktop search and indexing system, a GNUstep implementation of MacOS X's proprietary Spotlight (or Beagle/Tracker). Searches can be saved and are automatically updated if the corresponding files change. Indexing is done in the background and is switched off by default. To enable it and configure the search path, use the dedicated module in the <b>SystemPreferences</b>(1) application.</p>
<p>There are several accompanying programs which normally are not intended to be invoked directly by the user. Some of them run as daemons and are launched automatically. Here is a short description:</p> <h3>gmds</h3>
<p>This daemon is responsible for maintaining the indexing database, located at <i>$HOME/GNUstep/Library/gmds</i>.</p> <h3>mdextractor</h3>
<p>Runs in the background (if indexing is turned on) and extracts file contents, updating the database.</p> <h3>mdfind</h3>
<p>See <b>mdfind</b>(1).</p> <h2>OPTIONS</h2>
<p>Like most GNUstep applications, <b>MDFinder</b> does not support any command-line options (except the standard GNUstep ones).</p> <h2>SEE ALSO</h2>
<p><b>mdfind</b>(1), <b>SystemPreferences</b>(1), <b>GWorkspace</b>(1), <b><a href="/docs/linux/man/7-gnustep/">GNUstep</a></b>(7)</p> <h2>AUTHORS</h2>
<p><b>MDFinder</b> and GWMetadata were written by Enrico Sersale.</p>
<p>This manual page was added by Yavor Doganov &lt;yavor@gnu.org&gt; for the Debian distribution because the original program does not have one.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2014 Free Software Foundation, Inc.</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>

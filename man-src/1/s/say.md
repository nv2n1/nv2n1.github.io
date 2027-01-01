---
title: "say(1)"
name: "say"
section: "1"
letter: "s"
url: "/docs/linux/man/1-say/"
description: "say – convert text to audible speech using the GNUstep speech engine"
---

<p>say – convert text to audible speech using the GNUstep speech engine</p> <h2>SYNOPSIS</h2>
<pre><code>say [-f filename] [some_text]</code></pre><h2>DESCRIPTION</h2>
<p><b>say</b> is a simple GNUstep tool which uses the GNUstep Speech Engine to convert input text to audible speech and play it through the sound device.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f </b><i>filename</i></dt> 
<dd>Read input text from <i>filename</i></dd> 
<dt><i>some text</i></dt> 
<dd>Any text passed on the command line</dd>
</dl> <h2>EXAMPLES</h2>
<p>say -f foo.txt</p>
<p>say Hello, world!</p> <h2>SEE ALSO</h2>
<p><b>GSSpeechServer</b>(1), <b><a href="/docs/linux/man/7-gnustep/">GNUstep</a></b>(7).</p> <h2>AUTHORS</h2>
<p><b>say</b> was written by David Chisnall &lt;theraven@sucs.org&gt;. This man page was written by Yavor Doganov &lt;yavor@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Free Software Foundation, Inc.</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>

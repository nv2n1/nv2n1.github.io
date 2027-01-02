---
title: "fizmo-console-launcher(6)"
name: "fizmo-console-launcher"
section: "6"
letter: "f"
url: "/docs/linux/man/6-fizmo-console-launcher/"
description: "fizmo-console-launcher – helper script for launching fizmo-console as zcode-interpreter."
---

<p>fizmo-console-launcher – helper script for launching fizmo-console as zcode-interpreter.</p>
 <h2>SYNOPSIS</h2>
<pre><code>fizmo-console-launcher [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>In the context of the debian alternatives, fizmo-console is to be supposed to be launched as &quot;zcode-interpreter&quot;, which is what this script does. In case it is run in a terminal fizmo-console is invoked directly, else it is started inside a x-terminal-emulator.</p>
 <h2>OPTIONS</h2>
<p>All otions are passed directly to fizmo-console.</p>
 <h2>SEE ALSO</h2>
<p><b>fizmo-ncursesw-launcher(6),</b> <b>fizmo-ncursesw-sdl2(6)</b></p>
 <h2>AUTHOR</h2>
<p>This script was written by Stephen Kitt in the context of debian issue #812412.</p>

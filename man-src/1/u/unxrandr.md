---

title: "unxrandr(1)"
name: "unxrandr"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unxrandr/"
description: "unxrandr – inverse tool of xrandr"
---

<p>unxrandr - inverse tool of xrandr</p> <h2>SYNOPSIS</h2>
<pre><code>unxrandr</code></pre><h2>DESCRIPTION</h2>
<p><b>unxrandr</b> is a tool that queries the XRandR state using ARandR's libraries and outputs an <b>xrandr</b> command line that reproduces the state (as far as it is supported by the library).</p>
<p>The command</p> <p>sh -c &quot;<i>unxrandr</i>&quot;</p><p>should never modify the configured state.</p>
<p>It takes no options apart from <b>--help</b> and <b>--version</b>.</p> <h2>SEE ALSO</h2>
<p><b>man 1 arandr</b></p> <h2>Author</h2>
<p>chrysn &lt;chrysn@fsfe.org&gt;</p>

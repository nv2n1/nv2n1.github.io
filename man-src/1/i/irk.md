---
title: "irk(1)"
name: "irk"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irk/"
description: "irk – test program for irkerd"
---

<p>irk – test program for irkerd</p> <h2>SYNOPSIS</h2>
<pre><code>irk [target] [message text]</code></pre><h2>DESCRIPTION</h2>
<p>irk is a simple test program for <b>irkerd</b>(8). It will construct a simple JSON object and pass it to the daemon running on localhost.</p> <h2>OPTIONS</h2>
<p>irk takes the following options:</p>
<p>target</p>
<p>Which server and channel to join to announced the message. If not prefixed with &quot;irc:&quot;, it will prefix &quot;irc://chat.freenode.net/&quot; to the argument before passing it directly to irkerd. This argument is passed as the &quot;to&quot; parameter in the JSON object.</p>
<p>message</p>
<p>Which message to send to the target specified above. If the string &quot;-&quot;, the message will be read from standard input, with newlines stripped.</p> <h2>LIMITATIONS</h2>
<p>irk has no commandline usage and may be riddled with bugs.</p>
<p>irk doesn't know how to talk to your favorite VCS. You will generally want to use <b>irkerhook</b>(1) instead</p>
<p>irk has also all the limitations of irkerd.</p> <h2>SEE ALSO</h2>
<p><b>irkerhook</b>(1),</p> <h2>AUTHOR</h2>
<p>Eric S. Raymond &lt;esr@snark.thyrsus.com&gt;. See the project page at <b>http://www.catb.org/~esr/irker</b> for updates and other resources, including an installable repository hook script.</p>

---
title: "splitmail++(1)"
name: "splitmail"
section: "1"
letter: "s"
url: "/docs/linux/man/1-splitmail/"
description: "splitmail++ – split mailbox files prior to indexing"
---

<p>splitmail++ – split mailbox files prior to indexing</p> <h2>SYNOPSIS</h2>
<pre><code>splitmail++ -pprefix [ file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>splitmail++</b> is a utility to split a mailbox file (or standard input) comprised of multiple messages into multiple files of individual messages to facilitate indexing with <b><a href="/docs/linux/man/1-index/">index++</a></b>(1). The generated files have 5-digit increasing numbers appended to a common prefix. If the mailbox file has some non-mail header, then this is dumped to a file with the same prefix and _junk_header as the suffix.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b><i>prefix</i></dt> 
<dd>Specifies the common prefix.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The command:</p>
 <pre>splitmail++ -p msg sent_messages
</pre> 
<p>splits the mailbox sent_messages into files named msg.00001, msg.00002, and so on. Any non-mail header gets dumped to a file named msg_junk_header.</p> <h2>NOTE</h2>
<p>This utility hasn't been exhaustively tested.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-index/">index++</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Paul J. Lucas &lt;<i>pauljlucas@mac.com</i>&gt;</p>

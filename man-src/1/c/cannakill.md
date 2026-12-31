---

title: "cannakill(1)"
name: "cannakill"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cannakill/"
description: "cannakill – Terminate operation of the Kana-Kanji conversion server cannaserver"
---

<p>cannakill – Terminate operation of the Kana-Kanji conversion server cannaserver</p> <h2>SYNOPSIS</h2>
<pre><code>cannakill</code></pre><h2>DESCRIPTION</h2>
<p>cannakill terminates operation of Kana-Kanji conversion server <a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1). This causes the server to delete the socket and close all open dictionaries before terminating its processing.</p>
<p>The user who has started <a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1) or the super user can only use <a href="/docs/linux/man/1-cannakill/">cannakill</a>(1) to terminate operation of canncannaer.</p> <h2>FILES</h2>
<dl> 
<dt>/tmp/.iroha_unix/IROHA[:num]</dt> 
<dd>Socket</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1), <a href="/docs/linux/man/1-cannastat/">cannastat</a>(1), <a href="/docs/linux/man/1-cannacheck/">cannacheck</a>(1)</p>

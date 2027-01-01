---
title: "icecc(1)"
name: "icecc"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icecc/"
description: "icecc – Icecream compiler stub"
---

<p>icecc – Icecream compiler stub</p> <h2>SYNOPSIS</h2>
<pre><code>icecc
[compiler] [compile options] -o OBJECT -c SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>icecc is the Icecream compiler stub. It gets called in place of the actual compiler and transparently routes the compile requests to the Icecream network. You should not call icecc directly, but place the specific compiler stubs in your path: <b>export PATH=/usr/lib/icecc/bin:$PATH</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-icecream/">icecream</a>(7), <a href="/docs/linux/man/1-icecc-scheduler/">icecc-scheduler</a>(1), <a href="/docs/linux/man/1-iceccd/">iceccd</a>(1), icemon(1)</p> <h2>AUTHOR</h2>
<p>Cornelius Schumacher</p>

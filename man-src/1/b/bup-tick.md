---
title: "bup-tick(1)"
name: "bup-tick"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-tick/"
description: "bup-tick – wait for up to one second"
---

<p>bup-tick – wait for up to one second</p> <h2>SYNOPSIS</h2>
<pre><code>bup tick</code></pre><h2>DESCRIPTION</h2>
<p>bup tick waits until <a href="/docs/linux/man/2-time/">time</a>(2) returns a different value than it originally did. Since time() has a granularity of one second, this can cause a delay of up to one second.</p>
<p>This program is useful for writing tests that need to ensure a file date will be seen as modified. It is slightly better than <a href="/docs/linux/man/1-sleep/">sleep</a>(1) since it sometimes waits for less than one second.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>$ date; bup tick; date
Sat Feb  6 16:59:58 EST 2010
Sat Feb  6 16:59:59 EST 2010
    </pre> </dd>
</dl> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Avery Pennarun <a href="mailto:apenwarr@gmail.com">apenwarr@gmail.com</a>.</p>

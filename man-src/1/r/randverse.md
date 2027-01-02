---
title: "randverse(1)"
name: "randverse"
section: "1"
letter: "r"
url: "/docs/linux/man/1-randverse/"
description: "randverse – Displays a randomly selected verse from scripture"
---

<p>randverse – Displays a randomly selected verse from scripture</p> <h2>SYNOPSIS</h2>
<pre><code>randverse</code></pre><h2>DESCRIPTION</h2>
<p>Displays a verse selected at random from the King James Bible.</p>
<p>Note that you will run into trouble if you have dialin users whose scripts call <b>pppd</b> and you put the verse call into <i>/etc/profile</i>. The output might confuse the ppp programs.</p> <h2>BUGS</h2>
<p>Randverse does not inspect the context. If a verse comes in the middle of a sentence, the surrounding verses are not shown, even if they are necessary to the sense.</p> <h2>SEE ALSO</h2>
<p><i>verse</i>(1), <i>bible</i>(1)</p> <h2>AUTHOR</h2>
<p>Oliver ELphick &lt;Oliver.Elphick@lfix.co.uk&gt;</p>

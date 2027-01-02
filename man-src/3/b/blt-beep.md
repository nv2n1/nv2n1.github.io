---
title: "blt::beep(3)"
name: "blt-beep"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt-beep/"
description: "beep – ring the bell"
---

<p>beep – ring the bell</p> <h2>SYNOPSIS</h2>
<p>beep ?percent?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>beep</b> command rings the keyboard bell. <i>Percent</i> is relative to the base volume of the keyboard bell and can range from -100 to 100 inclusive.</p>
<p>If <i>percent</i> is nonnegative then the bell volume is:</p> <pre>
base - [(base * <i>percent</i>) / 100] + <i>percent</i></pre> <p>If <i>percent</i> is negative then the bell volume is:</p> <pre>
base + [(base * <i>percent</i>) / 100]</pre> <p>The default <i>percent</i> is 50.</p> <h2>EXAMPLE</h2> <pre>
beep</pre>  <h2>KEYWORDS</h2>
<p>bell, beep</p>

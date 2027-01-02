---
title: "jack-transport(1)"
name: "jack-transport"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack-transport/"
description: "jack-transport – Minimalist Jack Transport Interface"
---

<p>jack-transport – Minimalist Jack Transport Interface</p> <h2>SYNOPSIS</h2>
<pre><code>jack-transport</code></pre><h2>DESCRIPTION</h2>
<p>jack-transport is a minimalist Jack transport control interface using ncurses. It displays the transport state and current time, and provides standard operating keys.</p> <h2>COMMANDS</h2>
<p><b>s</b> : Start and stop transport. Aliased to [space]. <b>l</b> : Locate to entered time. Starting to type a number will also enter locate mode. <b>i</b> : Set forward &amp; backward increment to entered interval (default = 5 seconds). <b>z</b> : Locate to start (zero). <b>r</b> : Erase and refresh screen. <b>f</b> : Move forwards by increment. Aliased to [&gt;] and [right-arrow]. <b>b</b> : Move backwards by increment. Aliased to [&lt;] and [left-arrow]. <b>F</b> : Move forwards one minute. Aliased to [.] and [up-arrow]. <b>B</b> : Skip backwards one minute. Aliased to [,] and [down-arrow].</p> <h2>AUTHOR</h2>
<p>Rohan Drape http://rd.slavepianos.org/</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-jackd/">jackd</a>(1), jack-play(1)</p> <h2>AUTHOR</h2>
<p><b>Rohan Drape</b> &lt;rd@slavepianos.org&gt;</p>
<p>Author.</p>

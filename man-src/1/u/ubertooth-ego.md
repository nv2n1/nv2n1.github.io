---
title: "ubertooth-ego(1)"
name: "ubertooth-ego"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ubertooth-ego/"
description: "ubertooth-ego – Yuneec E-Go sniffing"
---

<p>ubertooth-ego – Yuneec E-Go sniffing</p> <h2>SYNOPSIS</h2>
<pre><code>ubertooth-ego -f</code></pre><h2>DESCRIPTION</h2>
<p>The Yuneec E-Go is an electric skateboard controlled by a wireless handheld remote. This handheld remote uses a custom protocol implemented in 2.4 GHz RF. <b>ubertooth-ego</b>(1) can sniff this protocol and interfere with its operation.</p> <h2>EXAMPLES</h2>
<p>Sniff the connection between an E-Go and its remote:</p>
 <pre>ubertooth-ego -f</pre> <p>Receive all E-Go packets on 2408 MHz:</p>
 <pre>ubertooth-ego -r -c 2408</pre> <p>Interfere with a connection:</p>
 <pre>ubertooth-ego -i</pre> <h2>OPTIONS</h2>
<p>Major modes:</p> <ul> <li><b>-f</b> : Sniff a connection by hopping along channels</li> <li><b>-r</b> : Continuously receive packets on a single channel (see <b>-c</b>)</li> <li><b>-i</b> : Interfere with a connection</li>
</ul> <p>Options:</p> <ul> <li><b>-c</b> : Channel to use for continuous receive (suggested: 2408, 2418, 2423, 2469)</li> <li><b>-U&lt;0-7&gt;</b> : Which Ubertooth device to use</li>
</ul> <h2>SEE ALSO</h2>
<p><b>ubertooth</b>(7): overview of Project Ubertooth</p> <h2>AUTHOR</h2>
<p>This manual page was written by Mike Ryan.</p> <h2>COPYRIGHT</h2>
<p><b>ubertooth-ego</b>(1) is Copyright (c) 2015 Mike Ryan. This tool is released under the GPLv2. Refer to <b>COPYING</b> for further details.</p>

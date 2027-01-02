---
title: "home_bbs(1)"
name: "home_bbs"
section: "1"
letter: "h"
url: "/docs/linux/man/1-home_bbs/"
description: "home_bbs – find home BBS or force a home BBS for the callsign"
---

<p>home_bbs – find home BBS or force a home BBS for the callsign</p> <h2>SYNOPSIS</h2>
<pre><code>home_bbs &lt;user_callsign&gt; [&lt;bbs_callsign&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>When only callsign is specified, <b>home_bbs</b> scans the BBS database and tries to find the home BBS for the callsign. When also the address is specified, <b>home_bbs</b> changes the database to force the specified BBS as the home BBS for the callsign.</p> <h2>FILES</h2>
<p>/var/ax25/mail_routes</p> <h2>SEE ALSO</h2>
<p><b>update_routes</b>(1)</p> <h2>AUTHOR</h2>
<p>Radek Burget OK2JBG &lt;radkovo@centrum.cz&gt;</p>

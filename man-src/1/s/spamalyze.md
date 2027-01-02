---
title: "spamalyze(1)"
name: "spamalyze"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spamalyze/"
description: "spamalyze – Apply multiple Realtime Blackhole Lists to all messages in an mbox"
---

<p>spamalyze – Apply multiple Realtime Blackhole Lists to all messages in an mbox</p> <h2>SYNOPSIS</h2>
<pre><code>    spamalyze myspam.mbox
    spamalyze goodstuff.mbox
    tail -3000 some.mbox | spamalzse</code></pre><h2>DESCRIPTION</h2>
<p>Spamalyze reads in an mbox file containing multiple mail messages and looks up the originating server of each message on multiple Realtime Blackhole Lists. Spamalyze uses Net::RBLClient.</p>
<p>Spamalyze lets you find out what the impact would be of filtering via various RBL's.</p>
<p>The output report contains two sections. The first section has one line per email message, showing:</p>
<ul> <li>Sending IP address</li> <li>Sending hostname if any</li> <li>Whether the IP is on a small list of possibly spammish netblocks</li> <li>A list of letters representing RBL's which returned responses for this IP address</li>
</ul>
<p>The second section contains one line for each of the top RBL's. That is, the RBL's which produced the most hits. The RBL's are listed in decreasing order of hits. Each line contains:</p>
<ul> <li>The letter assigned to the RBL - &quot;A&quot; is the one with the most hits</li> <li>The domain name of the RBL</li> <li>The number of hits from the RBL</li>
</ul> <h2>OPTIONS</h2>
<p>No options.</p> <h2>SEE ALSO</h2>
<p><b>Net::RBLClient</b>(3)</p> <h2>AUTHOR</h2>
<p>Asher Blum &lt;<i>asher@wildspark.com</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004 Asher Blum. All rights reserved. This code is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "verse(1)"
name: "verse"
section: "1"
letter: "v"
url: "/docs/linux/man/1-verse/"
description: "verse – Displays a daily devotional verse from scripture"
---

<p>verse – Displays a daily devotional verse from scripture</p> <h2>SYNOPSIS</h2>
<pre><code>verse</code></pre><h2>DESCRIPTION</h2>
<p>Displays a verse taken from the database in <b>/usr/share/verse/daily.verse</b> that is specific for the current date.</p> <h2>INTEGRATION</h2>
<p>If you invoke <b>verse</b> from /etc/profile then the daily devotional verse will appear on each login for each user. Alternatively you could put the invocation of <b>verse</b> into the .profile of a user and have each user choose if he wants to use verse or not.</p>
<p>Note that you will run into trouble if you have dialin users whose scripts call pppd and put the verse call into /etc/profile. The output might confuse the ppp programs.</p> <h2>AUTHOR (of the verse program not the database)</h2>
<p>Christoph Lameter &lt;clameter@debian.org&gt;</p>

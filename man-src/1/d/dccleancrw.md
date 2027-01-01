---
title: "dccleancrw(1)"
name: "dccleancrw"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dccleancrw/"
description: "dccleancrw – Canon (CRW) RAW photo file recovery utility"
---

<p>dccleancrw – Canon (CRW) RAW photo file recovery utility</p> <h2>SYNOPSIS</h2>
<pre><code>dccleancrw crw_0001.crw crw_0002.crw ...</code></pre><h2>DESCRIPTION</h2>
<p>Because they are parsed from the end, Canon CRW files become unreadable if garbage data is appended to them, as often happens when files are recovered from damaged media. This program truncates CRW files to the correct size.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dcraw/">dcraw</a>(1)</p> <h2>AUTHOR</h2>
<p>Written by Dave Coffin. <br/> man page by Steve King for debian.</p>

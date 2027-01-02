---
title: "lp-list-bugs(1)"
name: "lp-list-bugs"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lp-list-bugs/"
description: "lp-list-bugs – briefly list status of Launchpad bugs"
---

<p>lp-list-bugs – briefly list status of Launchpad bugs</p> <h2>DESCRIPTION</h2>
<p><b>lp-list-bugs</b> takes one or more Launchpad bug numbers, and lists the status of each bug in a concise format. For example:</p>
 <pre>$ lp-list-bugs 3
Bug 3: Custom information for each translation team
  rosetta: Fix Released
  ubuntu: Invalid
  mono (Ubuntu): Invalid</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message and exit.</dd>
</dl> <h2>AUTHORS</h2>
<p><b>lp-list-bugs</b> and this manual page were written by Colin Watson &lt;cjwatson@ubuntu.com&gt;. Both are released under the terms of the GNU General Public License, version 3 or later.</p>

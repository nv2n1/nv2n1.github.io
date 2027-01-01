---
title: "gfusage(1)"
name: "gfusage"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfusage/"
description: "gfusage – display the current usage"
---

<p>gfusage – display the current usage</p> <h2>SYNOPSIS</h2>
<pre><code>gfusage [options] [name]</code></pre><h2>DESCRIPTION</h2>
<p><b>gfusage</b> displays the current usage for users or groups. If <i>name</i> is specified, it displays only the specified user or group. With the -g option, it displays the current usage for groups. The current usage is available for users or groups after building a table of the current usage by <b>gfedquota</b> and <b>gfquotacheck</b>.</p> <h2>OPTIONS</h2>
<p><b>-g</b></p>
<p>Displays the current usage for groups.</p>
<p><b>-h</b></p>
<p>Displays numbers in human readable format by adding a prefix multiplier symbol like &quot;M&quot; (mega). Since this option uses powers of 1024, &quot;M&quot; means 1,048,576.</p>
<p><b>-H</b></p>
<p>Displays numbers in human readable format by adding a prefix multiplier symbol like &quot;M&quot; (mega). Since this option uses powers of 1000, &quot;M&quot; means 1,000,000.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p> <h2>SEE ALSO</h2>
<p><b>gfdf</b>(1), <b>gfquota</b>(1)</p>

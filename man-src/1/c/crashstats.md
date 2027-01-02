---
title: "crashstats(1)"
name: "crashstats"
section: "1"
letter: "c"
url: "/docs/linux/man/1-crashstats/"
description: "crashstats – Display CrashMail statistics"
---

<p>crashstats – Display CrashMail statistics</p> <h2>SYNOPSIS</h2>
<pre><code>crashstats statsfile [SORT mode] [LAST7] [NONODES] [NOAREAS]</code></pre><h2>DESCRIPTION</h2>
<p>This command displays the statistics file created by CrashMail.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>statsfile</i></dt> 
<dd>The statistics file to look up information from.</dd> 
<dt><i>SORT mode</i></dt> 
<dd>This keywords specifies the sort mode (see below for list of sort modes).</dd> 
<dt><i>LAST7</i></dt> 
<dd>Displays detailed information about the flow of messages in areas for the last seven days.</dd> 
<dt><i>NONODES</i></dt> 
<dd>Hide node statistics.</dd> 
<dt><i>NOAREAS</i></dt> 
<dd>Hide area statistics.</dd>
</dl> <h2>SORT MODES</h2>
<dl> 
<dt><b>a</b></dt> 
<dd>Sort alphabetically.</dd> 
<dt><b>t</b></dt> 
<dd>Sort by total number of messages.</dd> 
<dt><b>m</b></dt> 
<dd>Sort by msgs/day.</dd> 
<dt><b>d</b></dt> 
<dd>Sort by first time messages were imported.</dd> 
<dt><b>l</b></dt> 
<dd>Sort by last time messages were imported.</dd> 
<dt><b>u</b></dt> 
<dd>Sort by number of dupes.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>crashmail</b>(1)</p> <h2>FILES</h2>
<p><i>crashmail.stats</i></p> <h2>AUTHOR</h2>
<p>CrashMail is written by Johan Billing &lt;billing@df.lth.se&gt;</p>
<p>This manual page was written by Peter Karlsson &lt;peter@softwolves.pp.se&gt;</p>

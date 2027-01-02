---
title: "xymond_hostdata(8)"
name: "xymond_hostdata"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xymond_hostdata/"
description: "xymond_hostdata – xymond worker module for storing historical client data"
---

<p>xymond_hostdata – xymond worker module for storing historical client data</p> <h2>SYNOPSIS</h2>
<pre><code>xymond_channel --channel=clichg xymond_hostdata</code></pre><h2>DESCRIPTION</h2>
<p>xymond_hostdata is a worker module for xymond, and as such it is normally run via the <i>xymond_channel(8)</i> program. Whenever a status column in Xymon changes to an alert state (usually red, yellow or purple), this module receives a copy of the latest Xymon client data sent by the host, and stores it on disk. This allows you to review all of the data collected by the Xymon client on the server around the time that a problem occurred. This can make troubleshooting incidents easier by providing a snapshot of the host status shortly before a problem became apparent.</p>
<p>Note: This module requires that <i>xymond(8)</i> is launched with the &quot;--store-clientlogs&quot; option enabled.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--minimum-free=N</dt> 
<dd>Sets the minimum percentage of free filesystem space on the $CLIENTLOGS directory. If there is less than N% free space, xymond_hostdata will not save the data. Default: 5  </dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>FILES</h2>
<p>All of the host data are stored in the $CLIENTLOGS directory, by default this is the $XYMONVAR/hostdata/ directory.</p>
 <h2>SEE ALSO</h2>
<p>xymond(8), xymond_channel(8), xymon(7)</p>

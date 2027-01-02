---
title: "xymond_distribute(8)"
name: "xymond_distribute"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xymond_distribute/"
description: "xymond_distribute – xymond worker module for distributing commands"
---

<p>xymond_distribute – xymond worker module for distributing commands</p> <h2>SYNOPSIS</h2>
<pre><code>xymond_channel --channel=enadis xymond_distribute [options]</code></pre><h2>DESCRIPTION</h2>
<p>xymond_distribute is a worker module for xymond, and as such it is normally run via the <i>xymond_channel(8)</i> program. It is used if you have multiple Xymon servers running in a master/slave configuration. xymond_distribute runs on the master server and receives &quot;drop&quot;, &quot;rename&quot;, &quot;enable&quot; and &quot;disable&quot; messages from xymond. xymond_distribute then forwards these to the other Xymon servers as standard xymon messages. So if a user on the master Xymon server disables a red status, xymond_distribute will forward this to the other Xymon servers so that the change happens everywhere.</p>
<p>NOTE: xymond_distribute does not check to see if a message has already been forwarded, so you can easily create forwarding loops.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--peer=HOSTNAME</dt> 
<dd>The peer that messages are forwarded to. If you have multiple peers, repeat this option.  </dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>xymond_channel(8), xymond(8), xymon(7)</p>

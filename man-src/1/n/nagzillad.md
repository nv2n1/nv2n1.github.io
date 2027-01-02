---
title: "nagzillad(1)"
name: "nagzillad"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nagzillad/"
description: "nagzillad – jabber relay bot daemon"
---

<p>nagzillad – jabber relay bot daemon</p> <h2>SYNOPSIS</h2>
<pre><code>nagzillad</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>nagzillad</b> command.</p>
<p><b>nagzillad</b> is a daemon that accepts a message to relay to either a jabber conference room or a specific jabber user. It takes no options but instead reads its configuration from its configuration file.</p> <h2>FILES</h2>
<dl> 
<dt><b>/etc/nagzillad/nagzillad.cfg</b></dt> 
<dd>The configuration file for the nagzilla daemon. Please see the comments in the file for informations on what to tweak.</dd> 
<dt><b>/var/log/nagzilla/nagzillad.log</b></dt> 
<dd>The logfile for the nagzilla daemon.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>nagzillac</b>(1).</p> <h2>AUTHOR</h2>
<p>nagzillad was written by Bill Mathews.</p>
<p>This manual page was written by Rhonda D'Vine &lt;rhonda@debian.org&gt; for the Debian project (and may be used by others).</p>

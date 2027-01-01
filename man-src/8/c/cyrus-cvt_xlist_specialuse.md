---
title: "cyrus-cvt_xlist_specialuse(8)"
name: "cyrus-cvt_xlist_specialuse"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-cvt_xlist_specialuse/"
description: "cvt_xlist_specialuse – Cyrus IMAP documentation"
---

<p>cvt_xlist_specialuse – Cyrus IMAP documentation</p>
<p>Convert legacy xlist-<i>flag</i> settings to user special-use annotations.</p> <h2>SYNOPSIS</h2>
<pre><code>cvt_xlist_specialuse [OPTIONS] mailbox...</code></pre><h2>DESCRIPTION</h2>
<p><b>cvt_xlist_specialuse</b> is a tool for converting xlist-<i>flag</i> settings from <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> to user special-use annotations.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Produce verbose output</dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>cvt_xlist_specialuse</b> user.*
</pre>
<p>Set special-use annotations for all users (unixhierarchysep: off)</p>
<pre><b>cvt_xlist_specialuse</b> user/*
</pre>
<p>Set special-use annotations for all users (unixhierarchysep: on)</p><h2>HISTORY</h2>
<p>The xlist-<i>flag</i> settings existed for a while in Cyrus IMAP 2.4, for setting special-use style flags for particular folder names (on a server-wide basis). This was deprecated at some point with the introduction of <i>RFC 6154</i>.</p>
<p>The <b>cvt_xlist_specialuse</b> tool was introduced in Cyrus IMAP 3.0 to aid administrators in upgrading from older deployments where xlist-<i>flag</i> settings had been in use.</p>  <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>

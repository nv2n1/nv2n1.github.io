---
title: "smcroute(8)"
name: "smcroute"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smcroute/"
description: "smcroute – smcroute"
---

<p>smcroute – smcroute</p> <h2>SYNOPSIS</h2>
<pre><code>smcroute [OPTIONS] [ARGS]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Start daemon</dd> 
<dt><b>-k</b></dt> 
<dd>Kill a running daemon</dd> 
<dt><b>-h</b></dt> 
<dd>This help text</dd> 
<dt><b>-v</b></dt> 
<dd>Show version</dd> 
<dt><b>-a</b> ARGS</dt> 
<dd>Add a multicast route</dd> 
<dt><b>-r</b> ARGS</dt> 
<dd>Remove a multicast route</dd> 
<dt><b>-j</b> ARGS</dt> 
<dd>Join a multicast group</dd> 
<dt><b>-l</b> ARGS</dt> 
<dd>Leave a multicast group</dd> 
<dt>&lt;------------- INBOUND <b>--------------</b>&gt;</dt> 
<dd>&lt;----- OUTBOUND <b>------</b>&gt;</dd> 
<dt><b>-a</b> &lt;IFNAME&gt; &lt;SOURCE-IP&gt; &lt;MULTICAST-GROUP&gt;</dt> 
<dd>&lt;IFNAME&gt; [&lt;IFNAME&gt; ...]</dd>
</dl>
<p><b>-r</b> &lt;IFNAME&gt; &lt;SOURCE-IP&gt; &lt;MULTICAST-GROUP&gt;</p>
<p><b>-j</b> &lt;IFNAME&gt; &lt;MULTICAST-GROUP&gt;</p>
<p><b>-l</b> &lt;IFNAME&gt; &lt;MULTICAST-GROUP&gt;</p>
<p>NOTE: This is a compatibility wrapper script for SMCRoute. Intended for</p>
<dl> 
<dt>use with old style startup scripts.</dt> 
<dd>It is recommended to migrate</dd>
<dd>to <i>/etc/smcroute.conf</i>, see the smcroute(8) man page for help.</dd></dl>

---
title: "stenocurl(1)"
name: "stenocurl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stenocurl/"
description: "stenocurl – curl wrapper to access Stenographer URLs"
---

<p><b>stenocurl </b>- curl wrapper to access Stenographer URLs <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>stenocurl /&lt;path&gt; [curl args...]</code></pre><h2>DESCRIPTION</h2>
<p>Runs '<i>curl</i>' against https://stenographerserver/path, returning data on STDOUT. Any arguments after the first are passed directly to '<i>curl</i>'.</p>
<p>This script is mostly used to access /debug/XXX URLs for Stenographer... for accessing packets, it's probably better to use the 'stenoread' wrapper around this script, which correctly passes packet requests into steno, then passes the results through tcpdump for easier handling.</p> <h2>OPTIONS</h2>
<p>This tool forwards its arguments to <i>curl</i>.</p>

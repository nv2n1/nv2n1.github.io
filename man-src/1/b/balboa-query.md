---
title: "balboa-query(1)"
name: "balboa-query"
section: "1"
letter: "b"
url: "/docs/linux/man/1-balboa-query/"
description: "balboa-query – Obtain information from pDNS about IP ranges"
---

<p>balboa-query – Obtain information from pDNS about IP ranges</p>

 <h2>SYNOPSIS</h2>
<pre><code>balboa query [netmask] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>This command allows the user to query a balboa endpoint for information regarding IPs from a given range.</p>

 <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b>[=false] 	help for query</p>

<p><b>-s</b>, <b>--sensor</b>=&quot;&quot; 	limit query to observations from single sensor</p>

<p><b>-u</b>, <b>--url</b>=&quot;http://localhost:8080/query&quot; URL of GraphQL interface to query</p>

<p><b>-v</b>, <b>--verbose</b>[=false] 	verbose mode</p>

 <h2>SEE ALSO</h2>
<p><b>balboa(1)</b></p>

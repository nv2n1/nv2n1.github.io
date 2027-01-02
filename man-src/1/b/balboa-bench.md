---
title: "balboa-bench(1)"
name: "balboa-bench"
section: "1"
letter: "b"
url: "/docs/linux/man/1-balboa-bench/"
description: "balboa-bench – Run a number of queries against given endpoint"
---

<p>balboa-bench – Run a number of queries against given endpoint</p>

 <h2>SYNOPSIS</h2>
<pre><code>balboa bench [flags]</code></pre><h2>DESCRIPTION</h2>
<p>This command issues a potentially large number of queries against a given GraphQL endpoint, for example for benchmarking. It does this in a concurrent fashion.</p>

 <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--count</b>=10000 	number of queries</p>

<p><b>-h</b>, <b>--help</b>[=false] 	help for bench</p>

<p><b>-u</b>, <b>--url</b>=&quot;http://localhost:8080/query&quot; URL of GraphQL interface to query</p>

<p><b>-v</b>, <b>--verbose</b>[=false] 	verbose mode</p>

 <h2>SEE ALSO</h2>
<p><b>balboa(1)</b></p>

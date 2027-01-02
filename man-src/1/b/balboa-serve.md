---
title: "balboa-serve(1)"
name: "balboa-serve"
section: "1"
letter: "b"
url: "/docs/linux/man/1-balboa-serve/"
description: "balboa-serve – Run the balboa frontend"
---

<p>balboa-serve – Run the balboa frontend</p>

 <h2>SYNOPSIS</h2>
<pre><code>balboa serve [flags]</code></pre><h2>DESCRIPTION</h2>
<p>This command starts the balboa frontend, accepting submissions and answering queries.</p>

 <h2>OPTIONS</h2>
<p><b>-b</b>, <b>--backend</b>=&quot;backend.yaml&quot; 	backend configuration file</p>

<p><b>-f</b>, <b>--feeders</b>=&quot;feeders.yaml&quot; 	feeders configuration file</p>

<p><b>-h</b>, <b>--help</b>[=false] 	help for serve</p>

<p><b>-l</b>, <b>--logfile</b>=&quot;/var/log/balboa.log&quot; 	log file path</p>

<p><b>-j</b>, <b>--logjson</b>[=true] 	output log file as JSON</p>

<p><b>-p</b>, <b>--port</b>=8080 	port for GraphQL server</p>

<p><b>-r</b>, <b>--rest-port</b>=8088 	port for REST server</p>

<p><b>-s</b>, <b>--selectors</b>=&quot;selectors.yaml&quot; selectors configuration file</p>

<p><b>-v</b>, <b>--verbose</b>[=false] 	verbose mode</p>

 <h2>SEE ALSO</h2>
<p><b>balboa(1)</b></p>

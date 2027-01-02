---
title: "slinkwatch-run(1)"
name: "slinkwatch-run"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slinkwatch-run/"
description: "slinkwatch-run – Run the slinkwatch service"
---

<p>slinkwatch-run – Run the slinkwatch service</p>

 <h2>SYNOPSIS</h2>
<pre><code>slinkwatch run [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Run the slinkwatch service</p>

 <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--config</b>=&quot;config.yaml&quot; 	Configuration file</p>

<p><b>-d</b>, <b>--delta-bytes</b>=100 	threshold of bytes to be exceeded on interface to be marked as up</p>

<p><b>-h</b>, <b>--help</b>[=false] 	help for run</p>

<p><b>-i</b>, <b>--interfaces</b>=&quot;interfaces.tmpl&quot; Template file for interfaces</p>

<p><b>-p</b>, <b>--poll-interval</b>=5s 	poll time for interface changes</p>

<p><b>-r</b>, <b>--restart-command</b>=&quot;/etc/init.d/suricata restart&quot; 	Suricata restart command</p>

<p><b>-s</b>, <b>--service-name</b>=&quot;suricata.service&quot; systemd service name for Suricata service</p>

<p><b>-t</b>, <b>--target-file</b>=&quot;/etc/suricata/interfaces.yaml&quot; 	Target YAML file with interface information</p>

 <h2>SEE ALSO</h2>
<p><b>slinkwatch(1)</b></p>

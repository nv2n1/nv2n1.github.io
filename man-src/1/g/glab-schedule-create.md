---
title: "glab-schedule-create(1)"
name: "glab-schedule-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-schedule-create/"
description: "glab-schedule-create – Schedule a new pipeline."
---

<p>glab-schedule-create – Schedule a new pipeline.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab schedule create [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Schedule a new pipeline.</p>

 <h2>OPTIONS</h2>
<p><b>--active</b>[=true] 	Whether or not the schedule is active.</p>

<p><b>--cron</b>=&quot;&quot; 	Cron interval pattern.</p>

<p><b>--cronTimeZone</b>=&quot;UTC&quot; 	Cron timezone.</p>

<p><b>--description</b>=&quot;&quot; 	Description of the schedule.</p>

<p><b>--ref</b>=&quot;&quot; 	Target branch or tag.</p>

<p><b>--variable</b>=[] 	Pass variables to schedule in the format :.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab schedule create --cron &quot;0 * * * *&quot; --description &quot;Describe your pipeline here&quot; --ref &quot;main&quot; --variable &quot;foo:bar&quot; --variable &quot;baz:baz&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-schedule(1)</b></p>

---
title: "glab-schedule-update(1)"
name: "glab-schedule-update"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-schedule-update/"
description: "glab-schedule-update – Update a pipeline schedule."
---

<p>glab-schedule-update – Update a pipeline schedule.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab schedule update [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Update a pipeline schedule.</p>

 <h2>OPTIONS</h2>
<p><b>--active</b>[=to not change] 	Whether or not the schedule is active.</p>

<p><b>--create-variable</b>=[] 	Pass new variables to schedule in format :.</p>

<p><b>--cron</b>=&quot;&quot; 	Cron interval pattern.</p>

<p><b>--cronTimeZone</b>=&quot;&quot; 	Cron timezone.</p>

<p><b>--delete-variable</b>=[] 	Pass variables you want to delete from schedule in format .</p>

<p><b>--description</b>=&quot;&quot; 	Description of the schedule.</p>

<p><b>--ref</b>=&quot;&quot; 	Target branch or tag.</p>

<p><b>--update-variable</b>=[] 	Pass updated variables to schedule in format :.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab schedule update 10 --cron &quot;0 * * * *&quot; --description &quot;Describe your pipeline here&quot; --ref &quot;main&quot; --create-variable &quot;foo:bar&quot; --update-variable &quot;baz:baz&quot; --delete-variable &quot;qux&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-schedule(1)</b></p>

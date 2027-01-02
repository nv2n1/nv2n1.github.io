---
title: "glab-issue-update(1)"
name: "glab-issue-update"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-issue-update/"
description: "glab-issue-update – Update issue"
---

<p>glab-issue-update – Update issue</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab issue update [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Update issue</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--assignee</b>=[] 	Assign users by username. Prefix with '!' or '-' to remove from existing assignees, or '+' to add new. Otherwise, replace existing assignees with these users.</p>

<p><b>-c</b>, <b>--confidential</b>[=false] 	Make issue confidential</p>

<p><b>-d</b>, <b>--description</b>=&quot;&quot; 	Issue description. Set to &quot;-&quot; to open an editor.</p>

<p><b>-l</b>, <b>--label</b>=[] 	Add labels.</p>

<p><b>--lock-discussion</b>[=false] 	Lock discussion on issue.</p>

<p><b>-m</b>, <b>--milestone</b>=&quot;&quot; 	Title of the milestone to assign Set to &quot;&quot; or 0 to unassign.</p>

<p><b>-p</b>, <b>--public</b>[=false] 	Make issue public.</p>

<p><b>-t</b>, <b>--title</b>=&quot;&quot; 	Title of issue.</p>

<p><b>--unassign</b>[=false] 	Unassign all users.</p>

<p><b>-u</b>, <b>--unlabel</b>=[] 	Remove labels.</p>

<p><b>--unlock-discussion</b>[=false] 	Unlock discussion on issue.</p>

<p><b>-w</b>, <b>--weight</b>=0 	Set weight of the issue.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab issue update 42 --label ui,ux
glab issue update 42 --unlabel working
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-issue(1)</b></p>

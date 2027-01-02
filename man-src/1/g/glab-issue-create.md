---
title: "glab-issue-create(1)"
name: "glab-issue-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-issue-create/"
description: "glab-issue-create – Create an issue."
---

<p>glab-issue-create – Create an issue.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab issue create [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Create an issue.</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--assignee</b>=[] 	Assign issue to people by their <b>usernames</b>.</p>

<p><b>-c</b>, <b>--confidential</b>[=false] 	Set an issue to be confidential. Default: false.</p>

<p><b>-d</b>, <b>--description</b>=&quot;&quot; 	Issue description.</p>

<p><b>--due-date</b>=&quot;&quot; 	A date in 'YYYY-MM-DD' format.</p>

<p><b>--epic</b>=0 	ID of the epic to add the issue to.</p>

<p><b>-l</b>, <b>--label</b>=[] 	Add label by name. Multiple labels should be comma-separated.</p>

<p><b>--link-type</b>=&quot;relates_to&quot; 	Type for the issue link</p>

<p><b>--linked-issues</b>=[] 	The IIDs of issues that this issue links to.</p>

<p><b>--linked-mr</b>=0 	The IID of a merge request in which to resolve all issues.</p>

<p><b>-m</b>, <b>--milestone</b>=&quot;&quot; 	The global ID or title of a milestone to assign.</p>

<p><b>--no-editor</b>[=false] 	Don't open editor to enter a description. If set to true, uses prompt. Default: false.</p>

<p><b>--recover</b>[=false] 	Save the options to a file if the issue fails to be created. If the file exists, the options will be loaded from the recovery file. (EXPERIMENTAL.)</p>

<p><b>-e</b>, <b>--time-estimate</b>=&quot;&quot; 	Set time estimate for the issue.</p>

<p><b>-s</b>, <b>--time-spent</b>=&quot;&quot; 	Set time spent for the issue.</p>

<p><b>-t</b>, <b>--title</b>=&quot;&quot; 	Issue title.</p>

<p><b>--web</b>[=false] 	Continue issue creation with web interface.</p>

<p><b>-w</b>, <b>--weight</b>=0 	Issue weight. Valid values are greater than or equal to 0.</p>

<p><b>-y</b>, <b>--yes</b>[=false] 	Don't prompt for confirmation to submit the issue.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab issue create
glab issue new
glab issue create -m release-2.0.0 -t &quot;we need this feature&quot; --label important
glab issue new -t &quot;Fix CVE-YYYY-XXXX&quot; -l security --linked-mr 123
glab issue create -m release-1.0.1 -t &quot;security fix&quot; --label security --web --recover
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-issue(1)</b></p>

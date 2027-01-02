---
title: "glab-mr-create(1)"
name: "glab-mr-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-mr-create/"
description: "glab-mr-create – Create a new merge request."
---

<p>glab-mr-create – Create a new merge request.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab mr create [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Create a new merge request.</p>

 <h2>OPTIONS</h2>
<p><b>--allow-collaboration</b>[=false] 	Allow commits from other members.</p>

<p><b>-a</b>, <b>--assignee</b>=[] 	Assign merge request to people by their <b>usernames</b>.</p>

<p><b>--copy-issue-labels</b>[=false] 	Copy labels from issue to the merge request. Used with --related-issue.</p>

<p><b>--create-source-branch</b>[=false] 	Create a source branch if it does not exist.</p>

<p><b>-d</b>, <b>--description</b>=&quot;&quot; 	Supply a description for the merge request.</p>

<p><b>--draft</b>[=false] 	Mark merge request as a draft.</p>

<p><b>-f</b>, <b>--fill</b>[=false] 	Do not prompt for title or description, and just use commit info. Sets <b>push</b> to <b>true</b>, and pushes the branch.</p>

<p><b>--fill-commit-body</b>[=false] 	Fill description with each commit body when multiple commits. Can only be used with --fill.</p>

<p><b>-H</b>, <b>--head</b>=&quot;&quot; 	Select another head repository using the <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format, the project ID, or the full URL.</p>

<p><b>-l</b>, <b>--label</b>=[] 	Add label by name. Multiple labels should be comma-separated.</p>

<p><b>-m</b>, <b>--milestone</b>=&quot;&quot; 	The global ID or title of a milestone to assign.</p>

<p><b>--no-editor</b>[=false] 	Don't open editor to enter a description. If true, uses prompt. Defaults to false.</p>

<p><b>--push</b>[=false] 	Push committed changes after creating merge request. Make sure you have committed changes.</p>

<p><b>--recover</b>[=false] 	Save the options to a file if the merge request creation fails. If the file exists, the options are loaded from the recovery file. (EXPERIMENTAL.)</p>

<p><b>-i</b>, <b>--related-issue</b>=&quot;&quot; 	Create a merge request for an issue. If --title is not provided, uses the issue title.</p>

<p><b>--remove-source-branch</b>[=false] 	Remove source branch on merge.</p>

<p><b>--reviewer</b>=[] 	Request review from users by their <b>usernames</b>.</p>

<p><b>--signoff</b>[=false] 	Append a DCO signoff to the merge request description.</p>

<p><b>-s</b>, <b>--source-branch</b>=&quot;&quot; 	Create a merge request from this branch. Default is the current branch.</p>

<p><b>--squash-before-merge</b>[=false] 	Squash commits into a single commit when merging.</p>

<p><b>-b</b>, <b>--target-branch</b>=&quot;&quot; 	The target or base branch into which you want your code merged into.</p>

<p><b>-t</b>, <b>--title</b>=&quot;&quot; 	Supply a title for the merge request.</p>

<p><b>-w</b>, <b>--web</b>[=false] 	Continue merge request creation in a browser.</p>

<p><b>--wip</b>[=false] 	Mark merge request as a draft. Alternative to --draft.</p>

<p><b>-y</b>, <b>--yes</b>[=false] 	Skip submission confirmation prompt. Use --fill to skip all optional prompts.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab mr new
glab mr create -a username -t &quot;fix annoying bug&quot;
glab mr create -f --draft --label RFC
glab mr create --fill --web
glab mr create --fill --fill-commit-body --yes
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-mr(1)</b></p>

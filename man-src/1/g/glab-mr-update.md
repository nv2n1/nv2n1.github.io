---
title: "glab-mr-update(1)"
name: "glab-mr-update"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-mr-update/"
description: "glab-mr-update – Update a merge request."
---

<p>glab-mr-update – Update a merge request.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab mr update [ | ] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Update a merge request.</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--assignee</b>=[] 	Assign users via username. Prefix with '!' or '-' to remove from existing assignees, '+' to add. Otherwise, replace existing assignees with given users.</p>

<p><b>-d</b>, <b>--description</b>=&quot;&quot; 	Merge request description. Set to &quot;-&quot; to open an editor.</p>

<p><b>--draft</b>[=false] 	Mark merge request as a draft.</p>

<p><b>-l</b>, <b>--label</b>=[] 	Add labels.</p>

<p><b>--lock-discussion</b>[=false] 	Lock discussion on merge request.</p>

<p><b>-m</b>, <b>--milestone</b>=&quot;&quot; 	Title of the milestone to assign. Set to &quot;&quot; or 0 to unassign.</p>

<p><b>-r</b>, <b>--ready</b>[=false] 	Mark merge request as ready to be reviewed and merged.</p>

<p><b>--remove-source-branch</b>[=false] 	Toggles the removal of the source branch on merge.</p>

<p><b>--reviewer</b>=[] 	Request review from users by their usernames. Prefix with '!' or '-' to remove from existing reviewers, '+' to add. Otherwise, replace existing reviewers with given users.</p>

<p><b>--squash-before-merge</b>[=false] 	Toggles the option to squash commits into a single commit when merging.</p>

<p><b>--target-branch</b>=&quot;&quot; 	Set target branch.</p>

<p><b>-t</b>, <b>--title</b>=&quot;&quot; 	Title of merge request.</p>

<p><b>--unassign</b>[=false] 	Unassign all users.</p>

<p><b>-u</b>, <b>--unlabel</b>=[] 	Remove labels.</p>

<p><b>--unlock-discussion</b>[=false] 	Unlock discussion on merge request.</p>

<p><b>--wip</b>[=false] 	Mark merge request as a work in progress. Alternative to --draft.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab mr update 23 --ready
$ glab mr update 23 --draft
# Updates the merge request for the current branch
$ glab mr update --draft
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-mr(1)</b></p>

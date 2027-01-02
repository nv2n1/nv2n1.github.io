---
title: "glab-mr-list(1)"
name: "glab-mr-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-mr-list/"
description: "glab-mr-list – List merge requests."
---

<p>glab-mr-list – List merge requests.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab mr list [flags]</code></pre><h2>DESCRIPTION</h2>
<p>List merge requests.</p>

 <h2>OPTIONS</h2>
<p><b>-A</b>, <b>--all</b>[=false] 	Get all merge requests.</p>

<p><b>-a</b>, <b>--assignee</b>=[] 	Get only merge requests assigned to users.</p>

<p><b>--author</b>=&quot;&quot; 	Filter merge request by author .</p>

<p><b>-c</b>, <b>--closed</b>[=false] 	Get only closed merge requests.</p>

<p><b>-d</b>, <b>--draft</b>[=false] 	Filter by draft merge requests.</p>

<p><b>-g</b>, <b>--group</b>=&quot;&quot; 	Select a group/subgroup. This option is ignored if a repo argument is set.</p>

<p><b>-l</b>, <b>--label</b>=[] 	Filter merge request by label .</p>

<p><b>-M</b>, <b>--merged</b>[=false] 	Get only merged merge requests.</p>

<p><b>-m</b>, <b>--milestone</b>=&quot;&quot; 	Filter merge request by milestone .</p>

<p><b>--not-draft</b>[=false] 	Filter by non-draft merge requests.</p>

<p><b>--not-label</b>=[] 	Filter merge requests by not having label .</p>

<p><b>-o</b>, <b>--order</b>=&quot;&quot; 	Order merge requests by . Order options: created_at, title, merged_at or updated_at.</p>

<p><b>-F</b>, <b>--output</b>=&quot;text&quot; 	Format output as: text, json.</p>

<p><b>-p</b>, <b>--page</b>=1 	Page number.</p>

<p><b>-P</b>, <b>--per-page</b>=30 	Number of items to list per page.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

<p><b>-r</b>, <b>--reviewer</b>=[] 	Get only merge requests with users as reviewer.</p>

<p><b>--search</b>=&quot;&quot; 	Filter by in title and description.</p>

<p><b>-S</b>, <b>--sort</b>=&quot;&quot; 	Sort merge requests by . Sort options: asc, desc.</p>

<p><b>-s</b>, <b>--source-branch</b>=&quot;&quot; 	Filter by source branch .</p>

<p><b>-t</b>, <b>--target-branch</b>=&quot;&quot; 	Filter by target branch .</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>glab mr list --all
glab mr ls -a
glab mr list --assignee=@me
glab mr list --reviewer=@me
glab mr list --source-branch=new-feature
glab mr list --target-branch=main
glab mr list --search &quot;this adds feature X&quot;
glab mr list --label needs-review
glab mr list --not-label waiting-maintainer-feedback,subsystem-x
glab mr list -M --per-page 10
glab mr list --draft
glab mr list --not-draft
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-mr(1)</b></p>

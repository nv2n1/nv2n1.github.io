---
title: "glab-incident-list(1)"
name: "glab-incident-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-incident-list/"
description: "glab-incident-list – List project incidents."
---

<p>glab-incident-list – List project incidents.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab incident list [flags]</code></pre><h2>DESCRIPTION</h2>
<p>List project incidents.</p>

 <h2>OPTIONS</h2>
<p><b>-A</b>, <b>--all</b>[=false] 	Get all incidents.</p>

<p><b>-a</b>, <b>--assignee</b>=&quot;&quot; 	Filter incident by assignee .</p>

<p><b>--author</b>=&quot;&quot; 	Filter incident by author .</p>

<p><b>-c</b>, <b>--closed</b>[=false] 	Get only closed incidents.</p>

<p><b>-C</b>, <b>--confidential</b>[=false] 	Filter by confidential incidents.</p>

<p><b>-g</b>, <b>--group</b>=&quot;&quot; 	Select a group or subgroup. Ignored if a repo argument is set.</p>

<p><b>--in</b>=&quot;title,description&quot; 	search in: title, description.</p>

<p><b>-l</b>, <b>--label</b>=[] 	Filter incident by label .</p>

<p><b>-m</b>, <b>--milestone</b>=&quot;&quot; 	Filter incident by milestone .</p>

<p><b>--not-assignee</b>=&quot;&quot; 	Filter incident by not being assigned to .</p>

<p><b>--not-author</b>=&quot;&quot; 	Filter incident by not being by author(s) .</p>

<p><b>--not-label</b>=[] 	Filter incident by lack of label .</p>

<p><b>-O</b>, <b>--output</b>=&quot;text&quot; 	Options: 'text' or 'json'.</p>

<p><b>-F</b>, <b>--output-format</b>=&quot;details&quot; 	Options: 'details', 'ids', 'urls'.</p>

<p><b>-p</b>, <b>--page</b>=1 	Page number.</p>

<p><b>-P</b>, <b>--per-page</b>=30 	Number of items to list per page.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

<p><b>--search</b>=&quot;&quot; 	Search in the fields defined by '--in'.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>glab incident list --all
glab incident ls --all
glab incident list --assignee=@me
glab incident list --milestone release-2.0.0 --opened
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-incident(1)</b></p>

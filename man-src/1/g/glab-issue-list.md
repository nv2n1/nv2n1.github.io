---
title: "glab-issue-list(1)"
name: "glab-issue-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-issue-list/"
description: "glab-issue-list – List project issues."
---

<p>glab-issue-list – List project issues.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab issue list [flags]</code></pre><h2>DESCRIPTION</h2>
<p>List project issues.</p>

 <h2>OPTIONS</h2>
<p><b>-A</b>, <b>--all</b>[=false] 	Get all issues.</p>

<p><b>-a</b>, <b>--assignee</b>=&quot;&quot; 	Filter issue by assignee .</p>

<p><b>--author</b>=&quot;&quot; 	Filter issue by author .</p>

<p><b>-c</b>, <b>--closed</b>[=false] 	Get only closed issues.</p>

<p><b>-C</b>, <b>--confidential</b>[=false] 	Filter by confidential issues.</p>

<p><b>-g</b>, <b>--group</b>=&quot;&quot; 	Select a group or subgroup. Ignored if a repo argument is set.</p>

<p><b>--in</b>=&quot;title,description&quot; 	search in: title, description.</p>

<p><b>-t</b>, <b>--issue-type</b>=&quot;&quot; 	Filter issue by its type. Options: issue, incident, test_case.</p>

<p><b>-i</b>, <b>--iteration</b>=0 	Filter issue by iteration .</p>

<p><b>-l</b>, <b>--label</b>=[] 	Filter issue by label .</p>

<p><b>-m</b>, <b>--milestone</b>=&quot;&quot; 	Filter issue by milestone .</p>

<p><b>--not-assignee</b>=&quot;&quot; 	Filter issue by not being assigned to .</p>

<p><b>--not-author</b>=&quot;&quot; 	Filter issue by not being by author(s) .</p>

<p><b>--not-label</b>=[] 	Filter issue by lack of label .</p>

<p><b>-O</b>, <b>--output</b>=&quot;text&quot; 	Options: 'text' or 'json'.</p>

<p><b>-F</b>, <b>--output-format</b>=&quot;details&quot; 	Options: 'details', 'ids', 'urls'.</p>

<p><b>-p</b>, <b>--page</b>=1 	Page number.</p>

<p><b>-P</b>, <b>--per-page</b>=30 	Number of items to list per page.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

<p><b>--search</b>=&quot;&quot; 	Search in the fields defined by '--in'.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>glab issue list --all
glab issue ls --all
glab issue list --assignee=@me
glab issue list --milestone release-2.0.0 --opened
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-issue(1)</b></p>

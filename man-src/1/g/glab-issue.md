---
title: "glab-issue(1)"
name: "glab-issue"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-issue/"
description: "glab-issue – Work with GitLab issues."
---

<p>glab-issue – Work with GitLab issues.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab issue [command] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Work with GitLab issues.</p>

 <h2>OPTIONS</h2>
<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>glab issue list
glab issue create --label --confidential
glab issue view --web 123
glab issue note -m &quot;closing because !123 was merged&quot; &lt;issue number&gt;
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab(1)</b>, <b>glab-issue-board(1)</b>, <b>glab-issue-close(1)</b>, <b>glab-issue-create(1)</b>, <b>glab-issue-delete(1)</b>, <b>glab-issue-list(1)</b>, <b>glab-issue-note(1)</b>, <b>glab-issue-reopen(1)</b>, <b>glab-issue-subscribe(1)</b>, <b>glab-issue-unsubscribe(1)</b>, <b>glab-issue-update(1)</b>, <b>glab-issue-view(1)</b></p>

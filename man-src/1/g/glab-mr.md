---
title: "glab-mr(1)"
name: "glab-mr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-mr/"
description: "glab-mr – Create, view, and manage merge requests."
---

<p>glab-mr – Create, view, and manage merge requests.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab mr [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Create, view, and manage merge requests.</p>

 <h2>OPTIONS</h2>
<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>glab mr create --fill --label bugfix
glab mr merge 123
glab mr note -m &quot;needs to do X before it can be merged&quot; branch-foo
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab(1)</b>, <b>glab-mr-approve(1)</b>, <b>glab-mr-approvers(1)</b>, <b>glab-mr-checkout(1)</b>, <b>glab-mr-close(1)</b>, <b>glab-mr-create(1)</b>, <b>glab-mr-delete(1)</b>, <b>glab-mr-diff(1)</b>, <b>glab-mr-issues(1)</b>, <b>glab-mr-list(1)</b>, <b>glab-mr-merge(1)</b>, <b>glab-mr-note(1)</b>, <b>glab-mr-rebase(1)</b>, <b>glab-mr-reopen(1)</b>, <b>glab-mr-revoke(1)</b>, <b>glab-mr-subscribe(1)</b>, <b>glab-mr-todo(1)</b>, <b>glab-mr-unsubscribe(1)</b>, <b>glab-mr-update(1)</b>, <b>glab-mr-view(1)</b></p>

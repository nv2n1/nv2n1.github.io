---
title: "glab-stack(1)"
name: "glab-stack"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-stack/"
description: "glab-stack – Create, manage, and work with stacked diffs. (EXPERIMENTAL.)"
---

<p>glab-stack – Create, manage, and work with stacked diffs. (EXPERIMENTAL.)</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab stack [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Stacked diffs are a way of creating small changes that build upon each other to ultimately deliver a feature. This kind of workflow can be used to accelerate development time by continuing to build upon your changes, while earlier changes in the stack are reviewed and updated based on feedback.</p>

<p>This feature is experimental. It might be broken or removed without any prior notice. Read more about what experimental features mean at</p>
<p>⟨https://docs.gitlab.com/ee/policy/experiment-beta-support.html⟩</p>

<p>Use experimental features at your own risk.</p>

 <h2>OPTIONS</h2>
<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>glab stack create cool-new-feature
glab stack sync
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab(1)</b>, <b>glab-stack-amend(1)</b>, <b>glab-stack-create(1)</b>, <b>glab-stack-first(1)</b>, <b>glab-stack-last(1)</b>, <b>glab-stack-list(1)</b>, <b>glab-stack-move(1)</b>, <b>glab-stack-next(1)</b>, <b>glab-stack-prev(1)</b>, <b>glab-stack-reorder(1)</b>, <b>glab-stack-save(1)</b>, <b>glab-stack-switch(1)</b>, <b>glab-stack-sync(1)</b></p>

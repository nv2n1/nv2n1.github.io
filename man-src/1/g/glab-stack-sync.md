---
title: "glab-stack-sync(1)"
name: "glab-stack-sync"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-stack-sync/"
description: "glab-stack-sync – Sync and submit progress on a stacked diff. (EXPERIMENTAL.)"
---

<p>glab-stack-sync – Sync and submit progress on a stacked diff. (EXPERIMENTAL.)</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab stack sync [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Sync and submit progress on a stacked diff. This command runs these steps:</p>
<dl> 
<dt> 1.</dt> 
<dd>Optional. If working in a fork, select whether to push to the fork, or the upstream repository.</dd> 
<dt> 2.</dt> 
<dd>Pushes any amended changes to their merge requests.</dd> 
<dt> 3.</dt> 
<dd>Rebases any changes that happened previously in the stack.</dd> 
<dt> 4.</dt> 
<dd>Removes any branches that were already merged, or with a closed merge request.  </dd>
</dl>
<p>This feature is experimental. It might be broken or removed without any prior notice. Read more about what experimental features mean at</p>
<p>⟨https://docs.gitlab.com/ee/policy/experiment-beta-support.html⟩</p>

<p>Use experimental features at your own risk.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab stack sync
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-stack(1)</b></p>

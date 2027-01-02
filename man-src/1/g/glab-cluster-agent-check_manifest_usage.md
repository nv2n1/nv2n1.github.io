---
title: "glab-cluster-agent-check_manifest_usage(1)"
name: "glab-cluster-agent-check_manifest_usage"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-cluster-agent-check_manifest_usage/"
description: "glab-cluster-agent-check_manifest_usage – Check agent configuration files for built-in GitOps manifests usage. (EXPERIMENTAL.)"
---

<p>glab-cluster-agent-check_manifest_usage – Check agent configuration files for built-in GitOps manifests usage. (EXPERIMENTAL.)</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab cluster agent check_manifest_usage [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Checks the descendants of a group for registered agents with configuration files that rely on the deprecated GitOps manifests settings. The output can be piped to a tab-separated value (TSV) file.</p>

<p>This feature is experimental. It might be broken or removed without any prior notice. Read more about what experimental features mean at</p>
<p>⟨https://docs.gitlab.com/ee/policy/experiment-beta-support.html⟩</p>

<p>Use experimental features at your own risk.</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--agent-page</b>=1 	Page number for projects.</p>

<p><b>-A</b>, <b>--agent-per-page</b>=30 	Number of projects to list per page.</p>

<p><b>-g</b>, <b>--group</b>=&quot;&quot; 	Group ID to check.</p>

<p><b>-p</b>, <b>--page</b>=1 	Page number for projects.</p>

<p><b>-P</b>, <b>--per-page</b>=30 	Number of projects to list per page.</p>

<p><b>-r</b>, <b>--recursive</b>[=false] 	Recursively check subgroups.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>SEE ALSO</h2>
<p><b>glab-cluster-agent(1)</b></p>

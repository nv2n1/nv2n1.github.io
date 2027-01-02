---
title: "glab-cluster-agent-update-kubeconfig(1)"
name: "glab-cluster-agent-update-kubeconfig"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-cluster-agent-update-kubeconfig/"
description: "glab-cluster-agent-update-kubeconfig – Update selected kubeconfig."
---

<p>glab-cluster-agent-update-kubeconfig – Update selected kubeconfig.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab cluster agent update-kubeconfig [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Update selected kubeconfig for use with a GitLab agent for Kubernetes.</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--agent</b>=0 	The numeric agent ID to create the kubeconfig entry for.</p>

<p><b>--kubeconfig</b>=&quot;&quot; 	Use a particular kubeconfig file.</p>

<p><b>-u</b>, <b>--use-context</b>[=false] 	Use as default context.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>SEE ALSO</h2>
<p><b>glab-cluster-agent(1)</b></p>

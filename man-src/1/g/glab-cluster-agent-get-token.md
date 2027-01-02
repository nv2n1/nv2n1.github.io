---
title: "glab-cluster-agent-get-token(1)"
name: "glab-cluster-agent-get-token"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-cluster-agent-get-token/"
description: "glab-cluster-agent-get-token – Create and return a k8s_proxy-scoped personal access token to authenticate with a GitLab Agents for Kubernetes."
---

<p>glab-cluster-agent-get-token – Create and return a k8s_proxy-scoped personal access token to authenticate with a GitLab Agents for Kubernetes.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab cluster agent get-token [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Create and return a k8s_proxy-scoped personal access token to authenticate with a GitLab Agents for Kubernetes.</p>

<p>This command creates a personal access token that is valid until the end of the current day. You might receive an email from your GitLab instance that a new personal access token has been created.</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--agent</b>=0 	The numerical Agent ID to connect to.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>SEE ALSO</h2>
<p><b>glab-cluster-agent(1)</b></p>

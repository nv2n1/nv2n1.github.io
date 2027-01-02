---
title: "glab-cluster-agent-bootstrap(1)"
name: "glab-cluster-agent-bootstrap"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-cluster-agent-bootstrap/"
description: "glab-cluster-agent-bootstrap – Bootstrap a GitLab Agent for Kubernetes in a project."
---

<p>glab-cluster-agent-bootstrap – Bootstrap a GitLab Agent for Kubernetes in a project.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab cluster agent bootstrap agent-name [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Bootstrap a GitLab Agent for Kubernetes (agentk) in a project.</p>

<p>The first argument must be the name of the agent.</p>

<p>It requires the kubectl and flux commands to be accessible via $PATH.</p>

<p>This command consists of multiple idempotent steps:</p>
<dl> 
<dt> 1.</dt> 
<dd>Register the agent with the project.</dd> 
<dt> 2.</dt> 
<dd>Configure the agent.</dd> 
<dt> 3.</dt> 
<dd>Configure an environment with dashboard for the agent.</dd> 
<dt> 4.</dt> 
<dd>Create a token for the agent.</dd>
</dl> <ul> <li>If the agent has reached the maximum amount of tokens, the one that has not been used the longest is revoked and a new one is created.</li> <li>If the agent has not reached the maximum amount of tokens, a new one is created.</li>
</ul> <dl> 
<dt> 5.</dt> 
<dd>Push the Kubernetes Secret that contains the token to the cluster.</dd> 
<dt> 6.</dt> 
<dd>Create Flux HelmRepository and HelmRelease resource.</dd> 
<dt> 7.</dt> 
<dd>Commit and Push the created Flux Helm resources to the manifest path.</dd> 
<dt> 8.</dt> 
<dd>Trigger Flux reconciliation of GitLab Agent HelmRelease.   </dd>
</dl> <h2>OPTIONS</h2>
<p><b>--create-environment</b>[=true] 	Create an Environment for the GitLab Agent.</p>

<p><b>--environment-flux-resource-path</b>=&quot;helm.toolkit.fluxcd.io/v2beta1/namespaces//helmreleases/&quot; Flux Resource Path of the Environment for the GitLab Agent.</p>

<p><b>--environment-name</b>=&quot;/&quot; 	Name of the Environment for the GitLab Agent.</p>

<p><b>--environment-namespace</b>=&quot;&quot; 	Kubernetes namespace of the Environment for the GitLab Agent.</p>

<p><b>--flux-source-name</b>=&quot;flux-system&quot; 	Flux source name.</p>

<p><b>--flux-source-namespace</b>=&quot;flux-system&quot; 	Flux source namespace.</p>

<p><b>--flux-source-type</b>=&quot;git&quot; 	Source type of the flux-system, e.g. git, oci, helm, ...</p>

<p><b>--gitlab-agent-token-secret-name</b>=&quot;gitlab-agent-token&quot; Name of the Secret where the token for the GitLab Agent is stored. The helm-release-target-namespace is implied for the namespace of the Secret.</p>

<p><b>--helm-release-filepath</b>=&quot;gitlab-agent-helm-release.yaml&quot; Filepath within the GitLab Agent project to commit the Flux HelmRelease to.</p>

<p><b>--helm-release-name</b>=&quot;gitlab-agent&quot; 	Name of the Flux HelmRelease manifest.</p>

<p><b>--helm-release-namespace</b>=&quot;flux-system&quot; 	Namespace of the Flux HelmRelease manifest.</p>

<p><b>--helm-release-target-namespace</b>=&quot;gitlab-agent&quot; Namespace of the GitLab Agent deployment.</p>

<p><b>--helm-release-values</b>=[] 	Local path to values.yaml files</p>

<p><b>--helm-release-values-from</b>=[] 	Kubernetes object reference that contains the values.yaml data key in the format '/', where kind must be one of: (Secret,ConfigMap)</p>

<p><b>--helm-repository-filepath</b>=&quot;gitlab-helm-repository.yaml&quot; Filepath within the GitLab Agent project to commit the Flux HelmRepository to.</p>

<p><b>--helm-repository-name</b>=&quot;gitlab&quot; 	Name of the Flux HelmRepository manifest.</p>

<p><b>--helm-repository-namespace</b>=&quot;flux-system&quot; Namespace of the Flux HelmRepository manifest.</p>

<p><b>-b</b>, <b>--manifest-branch</b>=&quot;&quot; 	Branch to commit the Flux Manifests to. (default to the project default branch)</p>

<p><b>-p</b>, <b>--manifest-path</b>=&quot;&quot; 	Location of directory in Git repository for storing the GitLab Agent for Kubernetes Helm resources.</p>

<p><b>--no-reconcile</b>[=false] 	Do not trigger Flux reconciliation for GitLab Agent for Kubernetes Flux resource.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre># Bootstrap &quot;my-agent&quot; to root of Git project in CWD and trigger reconciliation
glab cluster agent bootstrap my-agent
# Bootstrap &quot;my-agent&quot; to &quot;manifests/&quot; of Git project in CWD and trigger reconciliation
# This is especially useful when &quot;flux bootstrap gitlab --path manifests/&quot; was used.
# Make sure that the &quot;--path&quot; from the &quot;flux bootstrap gitlab&quot; command matches
# the &quot;--manifest-path&quot; of the &quot;glab cluster agent bootstrap&quot; command.
glab cluster agent bootstrap my-agent --manifest-path manifests/
# Bootstrap &quot;my-agent&quot; to &quot;manifests/&quot; of Git project in CWD and do not manually trigger a reconilication
glab cluster agent bootstrap my-agent --manifest-path manifests/ --no-reconcile
# Bootstrap &quot;my-agent&quot; without configuring an environment
glab cluster agent bootstrap my-agent --create-environment=false
# Bootstrap &quot;my-agent&quot; and configure an environment with custom name and Kubernetes namespace
glab cluster agent bootstrap my-agent --environment-name production --environment-namespace default
# Bootstrap &quot;my-agent&quot; and pass additional GitLab Helm Chart values from a local file
glab cluster agent bootstrap my-agent --helm-release-values values.yaml
# Bootstrap &quot;my-agent&quot; and pass additional GitLab Helm Chart values from a Kubernetes ConfigMap
glab cluster agent bootstrap my-agent --helm-release-values-from ConfigMap/agent-config
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-cluster-agent(1)</b></p>

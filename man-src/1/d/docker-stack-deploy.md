---

title: "docker-stack-deploy(1)"
name: "docker-stack-deploy"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-stack-deploy/"
description: "docker-stack-deploy – Deploy a new stack or update an existing stack"
---

<p> docker-stack-deploy &#8211; Deploy a new stack or update an existing stack </p>
<h2>SYNOPSIS</h2>
<p> <code>docker stack deploy [OPTIONS] STACK</code> </p>
<h2>DESCRIPTION</h2>
<p> Deploy a new stack or update an existing stack </p>
<h2>OPTIONS</h2>
<p> <code>-c</code>, <code>--compose-file</code>=[] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Path to a Compose file, or &quot;-&quot; to read from stdin</p>
<p> <code>-h</code>, <code>--help</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>help for deploy</p>
<p> <code>--namespace</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Kubernetes namespace to use</p>
<p> <code>--prune</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Prune services that are no longer referenced</p>
<p> <code>--resolve-image</code>=&quot;always&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Query the registry to resolve image digest and supported platforms (&quot;always&quot;|&quot;changed&quot;|&quot;never&quot;)</p>
<p> <code>--with-registry-auth</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Send registry authentication details to Swarm agents</p>
<h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p> <code>--kubeconfig</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Kubernetes config file</p>
<p> <code>--orchestrator</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Orchestrator to use (swarm|kubernetes|all)</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-docker-stack/">docker-stack</a>(1)</code> </p>

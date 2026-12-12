---

title: "docker-stack-ps(1)"
name: "docker-stack-ps"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-stack-ps/"
description: "docker-stack-ps – List the tasks in the stack"
---

<p> docker-stack-ps &#8211; List the tasks in the stack </p>
<h2>SYNOPSIS</h2>
<p> <code>docker stack ps [OPTIONS] STACK</code> </p>
<h2>DESCRIPTION</h2>
<p> List the tasks in the stack </p>
<h2>OPTIONS</h2>
<p> <code>-f</code>, <code>--filter</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Filter output based on conditions provided</p>
<p> <code>--format</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Pretty-print tasks using a Go template</p>
<p> <code>-h</code>, <code>--help</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>help for ps</p>
<p> <code>--namespace</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Kubernetes namespace to use</p>
<p> <code>--no-resolve</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Do not map IDs to Names</p>
<p> <code>--no-trunc</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Do not truncate output</p>
<p> <code>-q</code>, <code>--quiet</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Only display task IDs</p>
<h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p> <code>--kubeconfig</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Kubernetes config file</p>
<p> <code>--orchestrator</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Orchestrator to use (swarm|kubernetes|all)</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-docker-stack/">docker-stack</a>(1)</code> </p>

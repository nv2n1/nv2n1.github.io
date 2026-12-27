---
title: "podman-kube(1)"
name: "podman-kube"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-kube/"
description: "podman-kube – Play containers, pods or volumes based on a structured input file"
---

<p>podman-kube – Play containers, pods or volumes based on a structured input file</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman kube subcommand</code></pre><h2>DESCRIPTION</h2>
<p>The kube command recreates containers, pods or volumes based on the input from a structured (like YAML) file input. Containers are automatically started.</p>

<p>Note: The kube commands in podman focus on simplifying the process of moving containers from podman to a Kubernetes environment and from a Kubernetes environment back to podman. Podman is not replicating the kubectl CLI. Once containers are deployed to a Kubernetes cluster from podman, please use <b>kubectl</b> to manage the workloads in the cluster.</p>
 <h2>COMMANDS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Command</b></td> <td><b>Man Page</b></td> <td><b>Description</b></td> </tr> <tr> <td>apply</td> <td>podman-kube-apply(1)</td> <td>Apply Kubernetes YAML based on containers, pods, or volumes to a Kubernetes cluster</td> </tr> <tr> <td>down</td> <td>podman-kube-down(1)</td> <td>Remove containers and pods based on Kubernetes YAML.</td> </tr> <tr> <td>generate</td> <td>podman-kube-generate(1)</td> <td>Generate Kubernetes YAML based on containers, pods or volumes.</td> </tr> <tr> <td>play</td> <td>podman-kube-play(1)</td> <td>Create containers, pods and volumes based on Kubernetes YAML.</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-pod(1)</b>, <b>podman-container(1)</b>, <b>podman-kube-play(1)</b>, <b>podman-kube-down(1)</b>, <b>podman-kube-generate(1)</b>, <b>podman-kube-apply(1)</b></p>
 <h2>HISTORY</h2>
<p>December 2018, Originally compiled by Brent Baude (bbaude at redhat dot com)</p>

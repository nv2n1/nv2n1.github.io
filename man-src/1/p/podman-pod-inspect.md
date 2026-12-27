---
title: "podman-pod-inspect(1)"
name: "podman-pod-inspect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-pod-inspect/"
description: "podman-pod-inspect – Display information describing a pod"
---

<p>podman-pod-inspect – Display information describing a pod</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman pod inspect [options] pod ...</code></pre><h2>DESCRIPTION</h2>
<p>Displays configuration and state information about a given pod. It also displays information about containers that belong to the pod.</p>
 <h2>OPTIONS</h2> <h3><b>--format</b>, <b>-f</b>=<i>format</i></h3>
<p>Change the default output format. This can be of a supported type like 'json' or a Go template. Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.BlkioDeviceReadBps</td> <td>Block I/O Device Read, in bytes/sec</td> </tr> <tr> <td>.BlkioDeviceWriteBps</td> <td>Block I/O Device Read, in bytes/sec</td> </tr> <tr> <td>.BlkioWeight</td> <td>Block I/O Weight</td> </tr> <tr> <td>.BlkioWeightDevice</td> <td>Block I/O Device Weight</td> </tr> <tr> <td>.CgroupParent</td> <td>Pod cgroup parent</td> </tr> <tr> <td>.CgroupPath</td> <td>Pod cgroup path</td> </tr> <tr> <td>.Containers</td> <td>Pod containers</td> </tr> <tr> <td>.CPUPeriod</td> <td>CPU period</td> </tr> <tr> <td>.CPUQuota</td> <td>CPU quota</td> </tr> <tr> <td>.CPUSetCPUs</td> <td>CPU Set CPUs</td> </tr> <tr> <td>.CPUSetMems</td> <td>CPU Set Mems</td> </tr> <tr> <td>.CPUShares</td> <td>CPU Shares</td> </tr> <tr> <td>.CreateCgroup</td> <td>Whether cgroup was created</td> </tr> <tr> <td>.CreateCommand</td> <td>Create command</td> </tr> <tr> <td>.Created ...</td> <td>Time when the pod was created</td> </tr> <tr> <td>.CreateInfra</td> <td>Whether infrastructure created</td> </tr> <tr> <td>.Devices</td> <td>Devices</td> </tr> <tr> <td>.ExitPolicy</td> <td>Exit policy</td> </tr> <tr> <td>.Hostname</td> <td>Pod hostname</td> </tr> <tr> <td>.ID</td> <td>Pod ID</td> </tr> <tr> <td>.InfraConfig ...</td> <td>Infra config (contains further fields)</td> </tr> <tr> <td>.InfraContainerID</td> <td>Pod infrastructure ID</td> </tr> <tr> <td>.InspectPodData ...</td> <td>Nested structure, for experts only</td> </tr> <tr> <td>.Labels ...</td> <td>Pod labels</td> </tr> <tr> <td>.LockNumber</td> <td>Number of the pod's Libpod lock</td> </tr> <tr> <td>.MemoryLimit</td> <td>Memory limit, bytes</td> </tr> <tr> <td>.MemorySwap</td> <td>Memory swap limit, in bytes</td> </tr> <tr> <td>.Mounts</td> <td>Mounts</td> </tr> <tr> <td>.Name</td> <td>Pod name</td> </tr> <tr> <td>.Namespace</td> <td>Namespace</td> </tr> <tr> <td>.NumContainers</td> <td>Number of containers in the pod</td> </tr> <tr> <td>.RestartPolicy</td> <td>Restart policy of the pod</td> </tr> <tr> <td>.SecurityOpts</td> <td>Security options</td> </tr> <tr> <td>.SharedNamespaces</td> <td>Pod shared namespaces</td> </tr> <tr> <td>.State</td> <td>Pod state</td> </tr> <tr> <td>.VolumesFrom</td> <td>Volumes from</td> </tr>
</table>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the pod name or ID, use the last created pod. Note: the last started pod can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h2>EXAMPLE</h2>
<p>Inspect specified pod:</p>

<pre>$ podman pod inspect foobar
[
     {
         &quot;Id&quot;: &quot;3513ca70583dd7ef2bac83331350f6b6c47d7b4e526c908e49d89ebf720e4693&quot;,
         &quot;Name&quot;: &quot;foobar&quot;,
         &quot;Labels&quot;: {},
         &quot;CgroupParent&quot;: &quot;/libpod_parent&quot;,
         &quot;CreateCgroup&quot;: true,
         &quot;Created&quot;: &quot;2018-08-08T11:15:18.823115347-05:00&quot;
         &quot;State&quot;: &quot;created&quot;,
         &quot;Hostname&quot;: &quot;&quot;,
         &quot;SharedNamespaces&quot;: [
              &quot;uts&quot;,
              &quot;ipc&quot;,
              &quot;net&quot;
         ]
         &quot;CreateInfra&quot;: false,
         &quot;InfraContainerID&quot;: &quot;1020dd70583dd7ff2bac83331350f6b6e007de0d026c908e49d89ebf891d4699&quot;
         &quot;CgroupPath&quot;: &quot;&quot;
         &quot;Containers&quot;: [
              {
                   &quot;id&quot;: &quot;d53f8bf1e9730281264aac6e6586e327429f62c704abea4b6afb5d8a2b2c9f2c&quot;,
                   &quot;state&quot;: &quot;configured&quot;
              }
         ]
     }
]
</pre>

<p>Show only pod name and state:</p>

<pre>$ podman pod inspect --format &quot;{{.Name}}\t{{.State}}&quot; mypod
mypod	Running
</pre>

<p>Show pod ID and number of containers:</p>

<pre>$ podman pod inspect mypod --format &quot;Pod {{.Name}} ({{.ID}}) has {{.NumContainers}} containers&quot;
Pod mypod (605f5f776e101a6e0ad11ea802cae25eabf299da77122f2963fa65dc6ccf6717) has 2 containers
</pre>

<p>Show pod creation time and shared namespaces:</p>

<pre>$ podman pod inspect mypod --format &quot;Created: {{.Created}}\nShared: {{.SharedNamespaces}}&quot;
Created: 2025-08-14 21:16:05.861363099 +0000 UTC
Shared: [net uts ipc]
</pre>

<p>Show pod resource limits:</p>

<pre>$ podman pod inspect --format &quot;Memory: {{.MemoryLimit}}, CPU Period: {{.CPUPeriod}}, CPU Quota: {{.CPUQuota}}&quot; mypod
Memory: 1073741824, CPU Period: 100000, CPU Quota: 50000
</pre>

<p>Show container IDs within the pod:</p>

<pre>$ podman pod inspect --format &quot;{{range .Containers}}{{.Id}}: {{.State}} {{end}}&quot; mypod
e907f7902decca9d6b600b4d3cca9541d9b89dd726b2af7ad2eba05d2a97083f: running c5a53050a31aed71c55cb6a31b9564c69a1009f77750f3f0e8093bd98fcd8918: running
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-pod(1)</b>, <b>podman-inspect(1)</b></p>
 <h2>HISTORY</h2>
<p>August 2018, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>

---
title: "podman-machine-inspect(1)"
name: "podman-machine-inspect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-machine-inspect/"
description: "podman-machine-inspect – Inspect one or more virtual machines"
---

<p>podman-machine-inspect – Inspect one or more virtual machines</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman machine inspect [options] [name] ...</code></pre><h2>DESCRIPTION</h2>
<p>Inspect one or more virtual machines</p>

<p>Obtain greater detail about Podman virtual machines. More than one virtual machine can be inspected at once.</p>

<p>The default machine name is <b>podman-machine-default</b>. If a machine name is not specified as an argument, then <b>podman-machine-default</b> will be inspected.</p>

<p>Rootless only.</p>
 <h2>OPTIONS</h2> <h3><b>--format</b></h3>
<p>Print results with a Go template.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.ConfigDir ...</td> <td>Machine configuration directory location</td> </tr> <tr> <td>.ConnectionInfo ...</td> <td>Machine connection information</td> </tr> <tr> <td>.Created ...</td> <td>Machine creation time (string, ISO3601)</td> </tr> <tr> <td>.LastUp ...</td> <td>Time when machine was last booted</td> </tr> <tr> <td>.Name</td> <td>Name of the machine</td> </tr> <tr> <td>.Resources ...</td> <td>Resources used by the machine</td> </tr> <tr> <td>.Rootful</td> <td>Whether the machine prefers rootful or rootless container execution</td> </tr> <tr> <td>.Rosetta</td> <td>Whether this machine uses Rosetta</td> </tr> <tr> <td>.SSHConfig ...</td> <td>SSH configuration info for communicating with machine</td> </tr> <tr> <td>.State</td> <td>Machine state</td> </tr> <tr> <td>.UserModeNetworking</td> <td>Whether this machine uses user-mode networking</td> </tr>
</table>
 <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h2>EXAMPLES</h2>
<p>Inspect the specified Podman machine.</p>

<pre>$ podman machine inspect podman-machine-default
[
     {
          &quot;ConfigDir&quot;: {
               &quot;Path&quot;: &quot;/Users/jacksparrow/.config/containers/podman/machine/applehv&quot;
          },
          &quot;ConnectionInfo&quot;: {
               &quot;PodmanSocket&quot;: {
                    &quot;Path&quot;: &quot;/var/folders/9r/n3056v597wv2cq8s2j80bdnw0000gn/T/podman/podman-machine-default-api.sock&quot;
               },
               &quot;PodmanPipe&quot;: null
          },
          &quot;Created&quot;: &quot;2025-02-11T14:12:48.231836+05:30&quot;,
          &quot;LastUp&quot;: &quot;2025-08-12T19:31:19.391294+05:30&quot;,
          &quot;Name&quot;: &quot;podman-machine-default&quot;,
          &quot;Resources&quot;: {
               &quot;CPUs&quot;: 6,
               &quot;DiskSize&quot;: 100,
               &quot;Memory&quot;: 6144,
               &quot;USBs&quot;: []
          },
          &quot;SSHConfig&quot;: {
               &quot;IdentityPath&quot;: &quot;/Users/jacksparrow/.local/share/containers/podman/machine/machine&quot;,
               &quot;Port&quot;: 53298,
               &quot;RemoteUsername&quot;: &quot;core&quot;
          },
          &quot;State&quot;: &quot;running&quot;,
          &quot;UserModeNetworking&quot;: true,
          &quot;Rootful&quot;: false,
          &quot;Rosetta&quot;: true
     }
]
</pre>

<p>Show machine name and state:</p>

<pre>$ podman machine inspect --format &quot;{{.Name}}\t{{.State}}&quot;
podman-machine-default running
</pre>

<p>Show machine resource information:</p>

<pre>$ podman machine inspect --format &quot;Machine: {{.Name}}\nCPUs: {{.Resources.CPUs}}\nMemory: {{.Resources.Memory}} bytes\nDisk: {{.Resources.DiskSize}} bytes&quot;
Machine: podman-machine-default
CPUs: 6
Memory: 6144 bytes
Disk: 100 bytes
</pre>

<p>Show machine configuration details:</p>

<pre>$ podman machine inspect --format &quot;{{.Name}}: {{.State}} (Rootful: {{.Rootful}}, User Networking: {{.UserModeNetworking}})&quot;
podman-machine-default: running (Rootful: false, User Networking: true)
</pre>

<p>Show machine uptime information:</p>

<pre>$ podman machine inspect --format &quot;Created: {{.Created}}\nLast Up: {{.LastUp}}\nState: {{.State}}&quot;
Created: 2025-02-11 14:12:48.231836 +0000 UTC
Last Up: 2025-08-12 19:31:19.391294 +0000 UTC
State: running
</pre>

<p>Show connection information:</p>

<pre>$ podman machine inspect --format &quot;Socket: {{.ConnectionInfo.PodmanSocket}}\nConfig Dir: {{.ConfigDir}}&quot;
Socket: {/var/folders/9r/n3056v597wv2cq8s2j80bdnw0000gn/T/podman/podman-machine-default-api.sock &lt;nil&gt;}
Config Dir: {/Users/jacksparrow/.config/containers/podman/machine/applehv &lt;nil&gt;}
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-machine(1)</b></p>
 <h2>HISTORY</h2>
<p>April 2022, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>

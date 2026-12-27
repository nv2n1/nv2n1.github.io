---
title: "podman-machine-list(1)"
name: "podman-machine-list"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-machine-list/"
description: "podman-machine-list – List virtual machines"
---

<p>podman-machine-list – List virtual machines</p>
 <h2>SYNOPSIS</h2>
<p>podman machine list [options]</p><p>podman machine ls [options]</p><h2>DESCRIPTION</h2>
<p>List Podman managed virtual machines.</p>

<p>Podman on MacOS and Windows requires a virtual machine. This is because containers are Linux - containers do not run on any other OS because containers' core functionality are tied to the Linux kernel. Podman machine must be used to manage MacOS and Windows machines, but can be optionally used on Linux.</p>

<p>Rootless only.</p>

<p>NOTE: The podman-machine configuration file is managed under the <b>$XDG_CONFIG_HOME/containers/podman/machine/</b> directory. Changing the <b>$XDG_CONFIG_HOME</b> environment variable while the machines are running can lead to unexpected behavior. (see podman(1))</p>
 <h2>OPTIONS</h2> <h3><b>--all-providers</b></h3>
<p>Show machines from all providers</p>
 <h3><b>--format</b>=<i>format</i></h3>
<p>Change the default output format. This can be of a supported type like 'json' or a Go template. Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.CPUs</td> <td>Number of CPUs</td> </tr> <tr> <td>.Created</td> <td>Time since VM creation</td> </tr> <tr> <td>.Default</td> <td>Is default machine</td> </tr> <tr> <td>.DiskSize</td> <td>Disk size of machine</td> </tr> <tr> <td>.IdentityPath</td> <td>Path to ssh identity file</td> </tr> <tr> <td>.LastUp</td> <td>Time since the VM was last run</td> </tr> <tr> <td>.Memory</td> <td>Allocated memory for machine</td> </tr> <tr> <td>.Name</td> <td>VM name</td> </tr> <tr> <td>.Port</td> <td>SSH Port to use to connect to VM</td> </tr> <tr> <td>.RemoteUsername</td> <td>VM Username for rootless Podman</td> </tr> <tr> <td>.Running</td> <td>Is machine running</td> </tr> <tr> <td>.Stream</td> <td>Stream name</td> </tr> <tr> <td>.Swap</td> <td>Allocated swap for machine</td> </tr> <tr> <td>.UserModeNetworking</td> <td>Whether machine uses user-mode networking</td> </tr> <tr> <td>.VMType</td> <td>VM type</td> </tr>
</table>
 <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h3><b>--noheading</b>, <b>-n</b></h3>
<p>Omit the table headings from the listing.</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>Only print the name of the machine. This also implies no table heading is printed.</p>
 <h2>EXAMPLES</h2>
<p>List all Podman machines.</p>

<pre>$ podman machine list
NAME                    VM TYPE     CREATED      LAST UP      CPUS        MEMORY      DISK SIZE
podman-machine-default  qemu        2 weeks ago  2 weeks ago  1           2.147GB     10.74GB
</pre>

<p>List all Podman machines using the specified table format.</p>

<pre>$ podman machine ls --format &quot;table {{.Name}}\t{{.VMType}}\t{{.Created}}\t{{.LastUp}}&quot;
NAME                    VM TYPE     CREATED      LAST UP
podman-machine-default  qemu        2 weeks ago  2 weeks ago
</pre>

<p>List all Podman machines in json format.</p>

<pre>$ podman machine ls --format json
[
    {
        &quot;Name&quot;: &quot;podman-machine-default&quot;,
        &quot;Default&quot;: false,
        &quot;Created&quot;: &quot;2021-12-27T10:36:14.373347492-05:00&quot;,
        &quot;Running&quot;: false,
        &quot;LastUp&quot;: &quot;2021-12-27T11:22:50.17333371-05:00&quot;,
        &quot;Stream&quot;: &quot;default&quot;,
        &quot;VMType&quot;: &quot;qemu&quot;,
        &quot;CPUs&quot;: 1,
        &quot;Memory&quot;: &quot;2147483648&quot;,
        &quot;DiskSize&quot;: &quot;10737418240&quot;
    }
]
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-machine(1)</b></p>
 <h2>HISTORY</h2>
<p>March 2021, Originally compiled by Ashley Cui acui@redhat.com ⟨mailto:acui@redhat.com⟩</p>

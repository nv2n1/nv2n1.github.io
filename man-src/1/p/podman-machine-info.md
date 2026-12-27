---
title: "podman-machine-info(1)"
name: "podman-machine-info"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-machine-info/"
description: "podman-machine-info – Display machine host info"
---

<p>podman-machine-info – Display machine host info</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman machine info</code></pre><h2>DESCRIPTION</h2>
<p>Display information pertaining to the machine host. Rootless only, as all <b>podman machine</b> commands can be only be used with rootless Podman.</p>

<p><i>Note</i>: The <b>DefaultMachine</b> field in the <b>Host</b> output does not suggest that one can set a default podman machine via system connections. This value represents the current active system connection associated with a podman machine. Regardless of the default system connection, the default podman machine will always be <b>podman-machine-default</b>.</p>
 <h2>OPTIONS</h2> <h3><b>--format</b>, <b>-f</b>=<i>format</i></h3>
<p>Change output format to &quot;json&quot; or a Go template.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Host ...</td> <td>Host information for local machine</td> </tr> <tr> <td>.Version ...</td> <td>Version of the machine</td> </tr>
</table>
 <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h2>EXAMPLES</h2>
<p>Display default Podman machine info.</p>

<pre>$ podman machine info
Host:
  Arch: amd64
  CurrentMachine: &quot;&quot;
  DefaultMachine: &quot;&quot;
  EventsDir: /run/user/3267/podman
  MachineConfigDir: /home/myusername/.config/containers/podman/machine/qemu
  MachineImageDir: /home/myusername/.local/share/containers/podman/machine/qemu
  MachineState: &quot;&quot;
  NumberOfMachines: 0
  OS: linux
  VMType: qemu
Version:
  APIVersion: 4.4.0
  Built: 1677097848
  BuiltTime: Wed Feb 22 15:30:48 2023
  GitCommit: aa196c0d5c9abd5800edf9e27587c60343a26c2b-dirty
  GoVersion: go1.20
  Os: linux
  OsArch: linux/amd64
  Version: 4.4.0
</pre>

<p>Display default Podman machine info formatted as json.</p>

<pre>$ podman machine info --format json
{
  &quot;Host&quot;: {
    &quot;Arch&quot;: &quot;amd64&quot;,
    &quot;CurrentMachine&quot;: &quot;&quot;,
    &quot;DefaultMachine&quot;: &quot;&quot;,
    &quot;EventsDir&quot;: &quot;/run/user/3267/podman&quot;,
    &quot;MachineConfigDir&quot;: &quot;/home/myusername/.config/containers/podman/machine/qemu&quot;,
    &quot;MachineImageDir&quot;: &quot;/home/myusername/.local/share/containers/podman/machine/qemu&quot;,
    &quot;MachineState&quot;: &quot;&quot;,
    &quot;NumberOfMachines&quot;: 0,
    &quot;OS&quot;: &quot;linux&quot;,
    &quot;VMType&quot;: &quot;qemu&quot;
  },
  &quot;Version&quot;: {
    &quot;APIVersion&quot;: &quot;4.4.0&quot;,
    &quot;Version&quot;: &quot;4.4.0&quot;,
    &quot;GoVersion&quot;: &quot;go1.20&quot;,
    &quot;GitCommit&quot;: &quot;aa196c0d5c9abd5800edf9e27587c60343a26c2b-dirty&quot;,
    &quot;BuiltTime&quot;: &quot;Wed Feb 22 15:30:48 2023&quot;,
    &quot;Built&quot;: 1677097848,
    &quot;OsArch&quot;: &quot;linux/amd64&quot;,
    &quot;Os&quot;: &quot;linux&quot;
  }
}
</pre>

<p>Display default Podman machine Host.Arch field.</p>

<pre>$ podman machine info --format &quot;{{ .Host.Arch }}&quot;
amd64
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-machine(1)</b></p>
 <h2>HISTORY</h2>
<p>June 2022, Originally compiled by Ashley Cui acui@redhat.com ⟨mailto:acui@redhat.com⟩</p>

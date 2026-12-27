---
title: "podman-system-info(1)"
name: "podman-system-info"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-system-info/"
description: "podman-info – Display Podman related system information"
---

<p>podman-info – Display Podman related system information</p>
 <h2>SYNOPSIS</h2>
<p>podman info [options]</p><p>podman system info [options]</p><h2>DESCRIPTION</h2>
<p>Displays information pertinent to the host, current storage stats, configured container registries, and build of podman.</p>
 <h2>OPTIONS</h2> <h3><b>--format</b>, <b>-f</b>=<i>format</i></h3>
<p>Change output format to &quot;json&quot; or a Go template.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Info pertaining to ...</b><b></b><b></b></td> </tr> <tr> <td>.Host ...</td> <td>...the host on which podman is running</td> </tr> <tr> <td>.Plugins ...</td> <td>...external plugins</td> </tr> <tr> <td>.Registries ...</td> <td>...configured registries</td> </tr> <tr> <td>.Store ...</td> <td>...the storage driver and paths</td> </tr> <tr> <td>.Version ...</td> <td>...podman version</td> </tr>
</table>

<p>Each of the above branch out into further subfields, more than can reasonably be enumerated in this document.</p>
 <h2>EXAMPLES</h2>
<p>Run <b>podman info</b> for a YAML formatted response:</p>

<pre>$ podman info
host:
  arch: amd64
  buildahVersion: 1.23.0
  cgroupControllers: []
  cgroupManager: systemd
  cgroupVersion: v2
  conmon:
    package: conmon-2.0.29-2.fc34.x86_64
    path: /usr/bin/conmon
    version: 'conmon version 2.0.29, commit: '
 cpu_utilization:
   idle_percent: 96.84
   system_percent: 0.71
   user_percent: 2.45
  cpus: 8
  distribution:
    distribution: fedora
    variant: workstation
    version: &quot;34&quot;
  eventLogger: journald
  hostname: localhost.localdomain
  idMappings:
    gidmap:
    - container_id: 0
      host_id: 3267
      size: 1
    - container_id: 1
      host_id: 100000
      size: 65536
    uidmap:
    - container_id: 0
      host_id: 3267
      size: 1
    - container_id: 1
      host_id: 100000
      size: 65536
  kernel: 5.13.13-200.fc34.x86_64
  linkmode: dynamic
  logDriver: journald
  memFree: 1833385984
  memTotal: 16401895424
  networkBackend: cni
  networkBackendInfo:
    backend: cni
    dns:
      package: podman-plugins-3.4.4-1.fc34.x86_64
      path: /usr/libexec/cni/dnsname
      version: |-
        CNI dnsname plugin
        version: 1.3.1
        commit: unknown
    package: |-
      containernetworking-plugins-1.0.1-1.fc34.x86_64
      podman-plugins-3.4.4-1.fc34.x86_64
    path: /usr/libexec/cni
  ociRuntime:
    name: crun
    package: crun-1.0-1.fc34.x86_64
    path: /usr/bin/crun
    version: |-
      crun version 1.0
      commit: 139dc6971e2f1d931af520188763e984d6cdfbf8
      spec: 1.0.0
      +SYSTEMD +SELINUX +APPARMOR +CAP +SECCOMP +EBPF +CRIU +YAJL
  os: linux
  pasta:
    executable: /usr/bin/passt
    package: passt-0^20221116.gace074c-1.fc34.x86_64
    version: |
      passt 0^20221116.gace074c-1.fc34.x86_64
      Copyright Red Hat
      GNU Affero GPL version 3 or later &lt;https://www.gnu.org/licenses/agpl-3.0.html&gt;
      This is free software: you are free to change and redistribute it.
      There is NO WARRANTY, to the extent permitted by law.
  remoteSocket:
    path: /run/user/3267/podman/podman.sock
  security:
    apparmorEnabled: false
    capabilities: CAP_CHOWN,CAP_DAC_OVERRIDE,CAP_FOWNER,CAP_FSETID,CAP_KILL,CAP_NET_BIND_SERVICE,CAP_SETFCAP,CAP_SETGID,CAP_SETPCAP,CAP_SETUID
    rootless: true
    seccompEnabled: true
    seccompProfilePath: /usr/share/containers/seccomp.json
    selinuxEnabled: true
  serviceIsRemote: false
  slirp4netns:
    executable: /bin/slirp4netns
    package: slirp4netns-1.1.12-2.fc34.x86_64
    version: |-
      slirp4netns version 1.1.12
      commit: 7a104a101aa3278a2152351a082a6df71f57c9a3
      libslirp: 4.4.0
      SLIRP_CONFIG_VERSION_MAX: 3
      libseccomp: 2.5.0
  swapFree: 15687475200
  swapTotal: 16886259712
  uptime: 47h 15m 9.91s (Approximately 1.96 days)
plugins:
  log:
  - k8s-file
  - none
  - journald
  network:
  - bridge
  - macvlan
  volume:
  - local
registries:
  search:
  - registry.fedoraproject.org
  - registry.access.redhat.com
  - docker.io
  - quay.io
store:
  containerStore:
    number: 9
    paused: 0
    running: 1
    stopped: 8
  graphDriverName: overlay
  graphOptions: {}
  graphRoot: /home/dwalsh/.local/share/containers/storage
  graphRootAllocated: 510389125120
  graphRootUsed: 129170714624
  graphStatus:
    Backing Filesystem: extfs
    Native Overlay Diff: &quot;true&quot;
    Supports d_type: &quot;true&quot;
    Using metacopy: &quot;false&quot;
  imageCopyTmpDir: /home/dwalsh/.local/share/containers/storage/tmp
  imageStore:
    number: 5
  runRoot: /run/user/3267/containers
  transientStore: false
  volumePath: /home/dwalsh/.local/share/containers/storage/volumes
version:
  APIVersion: 4.0.0
  Built: 1631648722
  BuiltTime: Tue Sep 14 15:45:22 2021
  GitCommit: 23677f92dd83e96d2bc8f0acb611865fb8b1a56d
  GoVersion: go1.16.6
  OsArch: linux/amd64
  Version: 4.0.0
</pre>

<p>Run <b>podman info --format json</b> for a JSON formatted response:</p>

<pre>$ podman info --format json
{
  &quot;host&quot;: {
    &quot;arch&quot;: &quot;amd64&quot;,
    &quot;buildahVersion&quot;: &quot;1.23.0&quot;,
    &quot;cgroupManager&quot;: &quot;systemd&quot;,
    &quot;cgroupVersion&quot;: &quot;v2&quot;,
    &quot;cgroupControllers&quot;: [],
    &quot;conmon&quot;: {
      &quot;package&quot;: &quot;conmon-2.0.29-2.fc34.x86_64&quot;,
      &quot;path&quot;: &quot;/usr/bin/conmon&quot;,
      &quot;version&quot;: &quot;conmon version 2.0.29, commit: &quot;
    },
    &quot;cpus&quot;: 8,
    &quot;distribution&quot;: {
      &quot;distribution&quot;: &quot;fedora&quot;,
      &quot;version&quot;: &quot;34&quot;
    },
    &quot;eventLogger&quot;: &quot;journald&quot;,
    &quot;hostname&quot;: &quot;localhost.localdomain&quot;,
    &quot;idMappings&quot;: {
      &quot;gidmap&quot;: [
	{
	  &quot;container_id&quot;: 0,
	  &quot;host_id&quot;: 3267,
	  &quot;size&quot;: 1
	},
	{
	  &quot;container_id&quot;: 1,
	  &quot;host_id&quot;: 100000,
	  &quot;size&quot;: 65536
	}
      ],
      &quot;uidmap&quot;: [
	{
	  &quot;container_id&quot;: 0,
	  &quot;host_id&quot;: 3267,
	  &quot;size&quot;: 1
	},
	{
	  &quot;container_id&quot;: 1,
	  &quot;host_id&quot;: 100000,
	  &quot;size&quot;: 65536
	}
      ]
    },
    &quot;kernel&quot;: &quot;5.13.13-200.fc34.x86_64&quot;,
    &quot;logDriver&quot;: &quot;journald&quot;,
    &quot;memFree&quot;: 1785753600,
    &quot;memTotal&quot;: 16401895424,
    &quot;networkBackend&quot;: &quot;cni&quot;,
    &quot;networkBackendInfo&quot;: {
      &quot;backend&quot;: &quot;cni&quot;,
      &quot;package&quot;: &quot;containernetworking-plugins-1.0.1-1.fc34.x86_64\npodman-plugins-3.4.4-1.fc34.x86_64&quot;,
      &quot;path&quot;: &quot;/usr/libexec/cni&quot;,
      &quot;dns&quot;: {
        &quot;version&quot;: &quot;CNI dnsname plugin\nversion: 1.3.1\ncommit: unknown&quot;,
        &quot;package&quot;: &quot;podman-plugins-3.4.4-1.fc34.x86_64&quot;,
        &quot;path&quot;: &quot;/usr/libexec/cni/dnsname&quot;
      }
    },
    &quot;ociRuntime&quot;: {
      &quot;name&quot;: &quot;crun&quot;,
      &quot;package&quot;: &quot;crun-1.0-1.fc34.x86_64&quot;,
      &quot;path&quot;: &quot;/usr/bin/crun&quot;,
      &quot;version&quot;: &quot;crun version 1.0\ncommit: 139dc6971e2f1d931af520188763e984d6cdfbf8\nspec: 1.0.0\n+SYSTEMD +SELINUX +APPARMOR +CAP +SECCOMP +EBPF +CRIU +YAJL&quot;
    },
    &quot;os&quot;: &quot;linux&quot;,
    &quot;remoteSocket&quot;: {
      &quot;path&quot;: &quot;/run/user/3267/podman/podman.sock&quot;
    },
    &quot;serviceIsRemote&quot;: false,
    &quot;security&quot;: {
      &quot;apparmorEnabled&quot;: false,
      &quot;capabilities&quot;: &quot;CAP_CHOWN,CAP_DAC_OVERRIDE,CAP_FOWNER,CAP_FSETID,CAP_KILL,CAP_NET_BIND_SERVICE,CAP_SETFCAP,CAP_SETGID,CAP_SETPCAP,CAP_SETUID&quot;,
      &quot;rootless&quot;: true,
      &quot;seccompEnabled&quot;: true,
      &quot;seccompProfilePath&quot;: &quot;/usr/share/containers/seccomp.json&quot;,
      &quot;selinuxEnabled&quot;: true
    },
    &quot;slirp4netns&quot;: {
      &quot;executable&quot;: &quot;/bin/slirp4netns&quot;,
      &quot;package&quot;: &quot;slirp4netns-1.1.12-2.fc34.x86_64&quot;,
      &quot;version&quot;: &quot;slirp4netns version 1.1.12\ncommit: 7a104a101aa3278a2152351a082a6df71f57c9a3\nlibslirp: 4.4.0\nSLIRP_CONFIG_VERSION_MAX: 3\nlibseccomp: 2.5.0&quot;
    },
    &quot;pasta&quot;: {
      &quot;executable&quot;: &quot;/usr/bin/passt&quot;,
      &quot;package&quot;: &quot;passt-0^20221116.gace074c-1.fc34.x86_64&quot;,
      &quot;version&quot;: &quot;passt 0^20221116.gace074c-1.fc34.x86_64\nCopyright Red Hat\nGNU Affero GPL version 3 or later \u003chttps://www.gnu.org/licenses/agpl-3.0.html\u003e\nThis is free software: you are free to change and redistribute it.\nThere is NO WARRANTY, to the extent permitted by law.\n&quot;
    },
    &quot;swapFree&quot;: 15687475200,
    &quot;swapTotal&quot;: 16886259712,
    &quot;uptime&quot;: &quot;47h 17m 29.75s (Approximately 1.96 days)&quot;,
    &quot;linkmode&quot;: &quot;dynamic&quot;
  },
  &quot;store&quot;: {
    &quot;configFile&quot;: &quot;/home/dwalsh/.config/containers/storage.conf&quot;,
    &quot;containerStore&quot;: {
      &quot;number&quot;: 9,
      &quot;paused&quot;: 0,
      &quot;running&quot;: 1,
      &quot;stopped&quot;: 8
    },
    &quot;graphDriverName&quot;: &quot;overlay&quot;,
    &quot;graphOptions&quot;: {
    },
    &quot;graphRoot&quot;: &quot;/home/dwalsh/.local/share/containers/storage&quot;,
    &quot;graphStatus&quot;: {
      &quot;Backing Filesystem&quot;: &quot;extfs&quot;,
      &quot;Native Overlay Diff&quot;: &quot;true&quot;,
      &quot;Supports d_type&quot;: &quot;true&quot;,
      &quot;Using metacopy&quot;: &quot;false&quot;
    },
    &quot;imageCopyTmpDir&quot;: &quot;/home/dwalsh/.local/share/containers/storage/tmp&quot;,
    &quot;imageStore&quot;: {
      &quot;number&quot;: 5
    },
    &quot;runRoot&quot;: &quot;/run/user/3267/containers&quot;,
    &quot;volumePath&quot;: &quot;/home/dwalsh/.local/share/containers/storage/volumes&quot;,
    &quot;transientStore&quot;: false
  },
  &quot;registries&quot;: {
    &quot;search&quot;: [
  &quot;registry.fedoraproject.org&quot;,
  &quot;registry.access.redhat.com&quot;,
  &quot;docker.io&quot;,
  &quot;quay.io&quot;
]
  },
  &quot;plugins&quot;: {
    &quot;volume&quot;: [
      &quot;local&quot;
    ],
    &quot;network&quot;: [
      &quot;bridge&quot;,
      &quot;macvlan&quot;
    ],
    &quot;log&quot;: [
      &quot;k8s-file&quot;,
      &quot;none&quot;,
      &quot;journald&quot;
    ]
  },
  &quot;version&quot;: {
    &quot;APIVersion&quot;: &quot;4.0.0&quot;,
    &quot;Version&quot;: &quot;4.0.0&quot;,
    &quot;GoVersion&quot;: &quot;go1.16.6&quot;,
    &quot;GitCommit&quot;: &quot;23677f92dd83e96d2bc8f0acb611865fb8b1a56d&quot;,
    &quot;BuiltTime&quot;: &quot;Tue Sep 14 15:45:22 2021&quot;,
    &quot;Built&quot;: 1631648722,
    &quot;OsArch&quot;: &quot;linux/amd64&quot;
  }
}
</pre>
 <h3>Extracting the list of container registries with a Go template</h3>
<p>If shell completion is enabled, type <b>podman info --format={{.</b> and then press <b>[TAB]</b> twice.</p>

<pre>$ podman info --format={{.
{{.Host.         {{.Plugins.      {{.Registries}}  {{.Store.        {{.Version.
</pre>

<p>Press <b>R</b> <b>[TAB]</b> <b>[ENTER]</b> to print the registries information.</p>

<pre>$ podman info -f {{.Registries}}
map[search:[registry.fedoraproject.org registry.access.redhat.com docker.io quay.io]]
$
</pre>

<p>The output still contains a map and an array. The map value can be extracted with</p>

<pre>$ podman info -f '{{index .Registries &quot;search&quot;}}'
[registry.fedoraproject.org registry.access.redhat.com docker.io quay.io]
</pre>

<p>The array can be printed as one entry per line</p>

<pre>$ podman info -f '{{range index .Registries &quot;search&quot;}}{{.}}\n{{end}}'
registry.fedoraproject.org
registry.access.redhat.com
docker.io
quay.io
</pre>
 <h3>Extracting the list of container registries from JSON with jq</h3>
<p>The command-line JSON processor <b>jq</b> can be used to extract the list of container registries.</p>

<pre>$ podman info -f json | jq '.registries[&quot;search&quot;]'
[
  &quot;registry.fedoraproject.org&quot;,
  &quot;registry.access.redhat.com&quot;,
  &quot;docker.io&quot;,
  &quot;quay.io&quot;
]
</pre>

<p>The array can be printed as one entry per line</p>

<pre>$ podman info -f json | jq -r '.registries[&quot;search&quot;] | .[]'
registry.fedoraproject.org
registry.access.redhat.com
docker.io
quay.io
</pre>

<p>Note, the Go template struct fields start with upper case. When running <b>podman info</b> or <b>podman info --format=json</b>, the same names start with lower case.</p>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>containers-registries.conf(5)</b>, <b>containers-storage.conf(5)</b></p>

---
title: "podman-container-inspect(1)"
name: "podman-container-inspect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-inspect/"
description: "podman-container-inspect – Display a container's configuration"
---

<p>podman-container-inspect – Display a container's configuration</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman container inspect [options] container [container ...]</code></pre><h2>DESCRIPTION</h2>
<p>This displays the low-level information on containers identified by name or ID. By default, this renders all results in a JSON array. If a format is specified, the given template is executed for each result.</p>
 <h2>OPTIONS</h2> <h3><b>--format</b>, <b>-f</b>=<i>format</i></h3>
<p>Format the output using the given Go template. The keys of the returned JSON can be used as the values for the --format flag (see examples below).</p>

<p>Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.AppArmorProfile</td> <td>AppArmor profile (string)</td> </tr> <tr> <td>.Args</td> <td>Command-line arguments (array of strings)</td> </tr> <tr> <td>.BoundingCaps</td> <td>Bounding capability set (array of strings)</td> </tr> <tr> <td>.Config ...</td> <td>Structure with config info</td> </tr> <tr> <td>.ConmonPidFile</td> <td>Path to file containing conmon pid (string)</td> </tr> <tr> <td>.Created ...</td> <td>Container creation time (string, ISO3601)</td> </tr> <tr> <td>.Dependencies</td> <td>Dependencies (array of strings)</td> </tr> <tr> <td>.Driver</td> <td>Storage driver (string)</td> </tr> <tr> <td>.EffectiveCaps</td> <td>Effective capability set (array of strings)</td> </tr> <tr> <td>.ExecIDs</td> <td>Exec IDs (array of strings)</td> </tr> <tr> <td>.GraphDriver ...</td> <td>Further details of graph driver (struct)</td> </tr> <tr> <td>.HostConfig ...</td> <td>Host config details (struct)</td> </tr> <tr> <td>.HostnamePath</td> <td>Path to file containing hostname (string)</td> </tr> <tr> <td>.HostsPath</td> <td>Path to container /etc/hosts file (string)</td> </tr> <tr> <td>.ID</td> <td>Container ID (full 64-char hash)</td> </tr> <tr> <td>.Image</td> <td>Container image ID (64-char hash)</td> </tr> <tr> <td>.ImageDigest</td> <td>Container image digest (sha256:+64-char hash)</td> </tr> <tr> <td>.ImageName</td> <td>Container image name (string)</td> </tr> <tr> <td>.IsInfra</td> <td>Is this an infra container? (string: true/false)</td> </tr> <tr> <td>.IsService</td> <td>Is this a service container? (string: true/false)</td> </tr> <tr> <td>.KubeExitCodePropagation</td> <td>Kube exit-code propagation (string)</td> </tr> <tr> <td>.LockNumber</td> <td>Number of the container's Libpod lock</td> </tr> <tr> <td>.MountLabel</td> <td>SELinux label of mount (string)</td> </tr> <tr> <td>.Mounts</td> <td>Mounts (array of strings)</td> </tr> <tr> <td>.Name</td> <td>Container name (string)</td> </tr> <tr> <td>.Namespace</td> <td>Container namespace (string)</td> </tr> <tr> <td>.NetworkSettings ...</td> <td>Network settings (struct)</td> </tr> <tr> <td>.OCIConfigPath</td> <td>Path to OCI config file (string)</td> </tr> <tr> <td>.OCIRuntime</td> <td>OCI runtime name (string)</td> </tr> <tr> <td>.Path</td> <td>Path to container command (string)</td> </tr> <tr> <td>.PidFile</td> <td>Path to file containing container PID (string)</td> </tr> <tr> <td>.Pod</td> <td>Parent pod (string)</td> </tr> <tr> <td>.ProcessLabel</td> <td>SELinux label of process (string)</td> </tr> <tr> <td>.ResolvConfPath</td> <td>Path to container's resolv.conf file (string)</td> </tr> <tr> <td>.RestartCount</td> <td>Number of times container has been restarted (int)</td> </tr> <tr> <td>.Rootfs</td> <td>Container rootfs (string)</td> </tr> <tr> <td>.SizeRootFs</td> <td>Size of rootfs, in bytes [1]</td> </tr> <tr> <td>.SizeRw</td> <td>Size of upper (R/W) container layer, in bytes [1]</td> </tr> <tr> <td>.State ...</td> <td>Container state info (struct)</td> </tr> <tr> <td>.StaticDir</td> <td>Path to container metadata dir (string)</td> </tr> <tr> <td>.UseImageHostname</td> <td>Use /etc/hostname from the image if it exists? (string: true/false)</td> </tr> <tr> <td></td> </tr> <tr> <td>.UseImageHosts</td> <td>Use /etc/hosts from the image? (string: true/false)</td> </tr> <tr> <td></td> </tr>
</table>

<p>[1] This format specifier requires the <b>--size</b> option</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--size</b>, <b>-s</b></h3>
<p>In addition to normal output, display the total file size if the type is a container.</p>
 <h2>EXAMPLES</h2>
<p>Inspect the specified container and print its information in json format.</p>

<pre>$ podman container inspect foobar
[
    {
        &quot;Id&quot;: &quot;99f66530fe9c7249f7cf29f78e8661669d5831cbe4ee80ea757d5e922dd6a8a6&quot;,
        &quot;Created&quot;: &quot;2021-09-16T06:09:08.936623325-04:00&quot;,
        &quot;Path&quot;: &quot;echo&quot;,
        &quot;Args&quot;: [
            &quot;hi&quot;
        ],
        &quot;State&quot;: {
            &quot;OciVersion&quot;: &quot;1.0.2-dev&quot;,
            &quot;Status&quot;: &quot;exited&quot;,
            &quot;Running&quot;: false,
            &quot;Paused&quot;: false,
            &quot;Restarting&quot;: false,
            &quot;OOMKilled&quot;: false,
            &quot;Dead&quot;: false,
            &quot;Pid&quot;: 0,
            &quot;ExitCode&quot;: 0,
            &quot;Error&quot;: &quot;&quot;,
            &quot;StartedAt&quot;: &quot;2021-09-16T06:09:09.033564436-04:00&quot;,
            &quot;FinishedAt&quot;: &quot;2021-09-16T06:09:09.036184314-04:00&quot;,
            &quot;Healthcheck&quot;: {
                &quot;Status&quot;: &quot;&quot;,
                &quot;FailingStreak&quot;: 0,
                &quot;Log&quot;: null
            }
        },
        &quot;Image&quot;: &quot;14119a10abf4669e8cdbdff324a9f9605d99697215a0d21c360fe8dfa8471bab&quot;,
        &quot;ImageName&quot;: &quot;docker.io/library/alpine:latest&quot;,
        &quot;Rootfs&quot;: &quot;&quot;,
        &quot;Pod&quot;: &quot;&quot;,
        &quot;ResolvConfPath&quot;: &quot;/run/user/3267/containers/overlay-containers/99f66530fe9c7249f7cf29f78e8661669d5831cbe4ee80ea757d5e922dd6a8a6/userdata/resolv.conf&quot;,
        &quot;HostnamePath&quot;: &quot;/run/user/3267/containers/overlay-containers/99f66530fe9c7249f7cf29f78e8661669d5831cbe4ee80ea757d5e922dd6a8a6/userdata/hostname&quot;,
        &quot;HostsPath&quot;: &quot;/run/user/3267/containers/overlay-containers/99f66530fe9c7249f7cf29f78e8661669d5831cbe4ee80ea757d5e922dd6a8a6/userdata/hosts&quot;,
        &quot;StaticDir&quot;: &quot;/home/dwalsh/.local/share/containers/storage/overlay-containers/99f66530fe9c7249f7cf29f78e8661669d5831cbe4ee80ea757d5e922dd6a8a6/userdata&quot;,
        &quot;OCIConfigPath&quot;: &quot;/home/dwalsh/.local/share/containers/storage/overlay-containers/99f66530fe9c7249f7cf29f78e8661669d5831cbe4ee80ea757d5e922dd6a8a6/userdata/config.json&quot;,
        &quot;OCIRuntime&quot;: &quot;crun&quot;,
        &quot;ConmonPidFile&quot;: &quot;/run/user/3267/containers/overlay-containers/99f66530fe9c7249f7cf29f78e8661669d5831cbe4ee80ea757d5e922dd6a8a6/userdata/conmon.pid&quot;,
        &quot;PidFile&quot;: &quot;/run/user/3267/containers/overlay-containers/99f66530fe9c7249f7cf29f78e8661669d5831cbe4ee80ea757d5e922dd6a8a6/userdata/pidfile&quot;,
        &quot;Name&quot;: &quot;foobar&quot;,
        &quot;RestartCount&quot;: 0,
        &quot;Driver&quot;: &quot;overlay&quot;,
        &quot;MountLabel&quot;: &quot;system_u:object_r:container_file_t:s0:c25,c695&quot;,
        &quot;ProcessLabel&quot;: &quot;system_u:system_r:container_t:s0:c25,c695&quot;,
        &quot;AppArmorProfile&quot;: &quot;&quot;,
        &quot;EffectiveCaps&quot;: [
            &quot;CAP_CHOWN&quot;,
            &quot;CAP_DAC_OVERRIDE&quot;,
            &quot;CAP_FOWNER&quot;,
            &quot;CAP_FSETID&quot;,
            &quot;CAP_KILL&quot;,
            &quot;CAP_NET_BIND_SERVICE&quot;,
            &quot;CAP_SETFCAP&quot;,
            &quot;CAP_SETGID&quot;,
            &quot;CAP_SETPCAP&quot;,
            &quot;CAP_SETUID&quot;,
        ],
        &quot;BoundingCaps&quot;: [
            &quot;CAP_CHOWN&quot;,
            &quot;CAP_DAC_OVERRIDE&quot;,
            &quot;CAP_FOWNER&quot;,
            &quot;CAP_FSETID&quot;,
            &quot;CAP_KILL&quot;,
            &quot;CAP_NET_BIND_SERVICE&quot;,
            &quot;CAP_SETFCAP&quot;,
            &quot;CAP_SETGID&quot;,
            &quot;CAP_SETPCAP&quot;,
            &quot;CAP_SETUID&quot;,
        ],
        &quot;ExecIDs&quot;: [],
        &quot;GraphDriver&quot;: {
            &quot;Name&quot;: &quot;overlay&quot;,
            &quot;Data&quot;: {
                &quot;LowerDir&quot;: &quot;/home/dwalsh/.local/share/containers/storage/overlay/e2eb06d8af8218cfec8210147357a68b7e13f7c485b991c288c2d01dc228bb68/diff&quot;,
                &quot;UpperDir&quot;: &quot;/home/dwalsh/.local/share/containers/storage/overlay/8f3d70434a3db17410ec4710caf4f251f3e4ed0a96a08124e4b3d4af0a0ea300/diff&quot;,
                &quot;WorkDir&quot;: &quot;/home/dwalsh/.local/share/containers/storage/overlay/8f3d70434a3db17410ec4710caf4f251f3e4ed0a96a08124e4b3d4af0a0ea300/work&quot;
            }
        },
        &quot;Mounts&quot;: [],
        &quot;Dependencies&quot;: [],
        &quot;NetworkSettings&quot;: {
            &quot;EndpointID&quot;: &quot;&quot;,
            &quot;Gateway&quot;: &quot;&quot;,
            &quot;IPAddress&quot;: &quot;&quot;,
            &quot;IPPrefixLen&quot;: 0,
            &quot;IPv6Gateway&quot;: &quot;&quot;,
            &quot;GlobalIPv6Address&quot;: &quot;&quot;,
            &quot;GlobalIPv6PrefixLen&quot;: 0,
            &quot;MacAddress&quot;: &quot;&quot;,
            &quot;Bridge&quot;: &quot;&quot;,
            &quot;SandboxID&quot;: &quot;&quot;,
            &quot;HairpinMode&quot;: false,
            &quot;LinkLocalIPv6Address&quot;: &quot;&quot;,
            &quot;LinkLocalIPv6PrefixLen&quot;: 0,
            &quot;Ports&quot;: {},
            &quot;SandboxKey&quot;: &quot;&quot;
        },
        &quot;Namespace&quot;: &quot;&quot;,
        &quot;IsInfra&quot;: false,
        &quot;Config&quot;: {
            &quot;Hostname&quot;: &quot;99f66530fe9c&quot;,
            &quot;Domainname&quot;: &quot;&quot;,
            &quot;User&quot;: &quot;&quot;,
            &quot;AttachStdin&quot;: false,
            &quot;AttachStdout&quot;: false,
            &quot;AttachStderr&quot;: false,
            &quot;Tty&quot;: false,
            &quot;OpenStdin&quot;: false,
            &quot;StdinOnce&quot;: false,
            &quot;Env&quot;: [
                &quot;PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin&quot;,
                &quot;TERM=xterm&quot;,
                &quot;container=podman&quot;,
                &quot;HOME=/root&quot;,
                &quot;HOSTNAME=99f66530fe9c&quot;
            ],
            &quot;Cmd&quot;: [
                &quot;echo&quot;,
                &quot;hi&quot;
            ],
            &quot;Image&quot;: &quot;docker.io/library/alpine:latest&quot;,
            &quot;Volumes&quot;: null,
            &quot;WorkingDir&quot;: &quot;/&quot;,
            &quot;Entrypoint&quot;: &quot;&quot;,
            &quot;OnBuild&quot;: null,
            &quot;Labels&quot;: null,
            &quot;Annotations&quot;: {
                &quot;io.container.manager&quot;: &quot;libpod&quot;,
                &quot;io.kubernetes.cri-o.Created&quot;: &quot;2021-09-16T06:09:08.936623325-04:00&quot;,
                &quot;org.opencontainers.image.stopSignal&quot;: &quot;15&quot;
            },
            &quot;StopSignal&quot;: 15,
            &quot;CreateCommand&quot;: [
                &quot;podman&quot;,
                &quot;run&quot;,
                &quot;--name&quot;,
                &quot;foobar&quot;,
                &quot;alpine&quot;,
                &quot;echo&quot;,
                &quot;hi&quot;
            ],
            &quot;Timezone&quot;: &quot;local&quot;,
            &quot;Umask&quot;: &quot;0022&quot;,
            &quot;Timeout&quot;: 0,
            &quot;StopTimeout&quot;: 10
        },
        &quot;HostConfig&quot;: {
            &quot;Binds&quot;: [],
            &quot;CgroupManager&quot;: &quot;systemd&quot;,
            &quot;CgroupMode&quot;: &quot;private&quot;,
            &quot;ContainerIDFile&quot;: &quot;&quot;,
            &quot;LogConfig&quot;: {
                &quot;Type&quot;: &quot;journald&quot;,
                &quot;Config&quot;: null,
                &quot;Path&quot;: &quot;&quot;,
                &quot;Tag&quot;: &quot;&quot;,
                &quot;Size&quot;: &quot;0B&quot;
            },
            &quot;NetworkMode&quot;: &quot;slirp4netns&quot;,
            &quot;PortBindings&quot;: {},
            &quot;RestartPolicy&quot;: {
                &quot;Name&quot;: &quot;&quot;,
                &quot;MaximumRetryCount&quot;: 0
            },
            &quot;AutoRemove&quot;: false,
            &quot;VolumeDriver&quot;: &quot;&quot;,
            &quot;VolumesFrom&quot;: null,
            &quot;CapAdd&quot;: [],
            &quot;CapDrop&quot;: [],
            &quot;Dns&quot;: [],
            &quot;DnsOptions&quot;: [],
            &quot;DnsSearch&quot;: [],
            &quot;ExtraHosts&quot;: [],
            &quot;GroupAdd&quot;: [],
            &quot;IpcMode&quot;: &quot;shareable&quot;,
            &quot;Cgroup&quot;: &quot;&quot;,
            &quot;Cgroups&quot;: &quot;default&quot;,
            &quot;Links&quot;: null,
            &quot;OomScoreAdj&quot;: 0,
            &quot;PidMode&quot;: &quot;private&quot;,
            &quot;Privileged&quot;: false,
            &quot;PublishAllPorts&quot;: false,
            &quot;ReadonlyRootfs&quot;: false,
            &quot;SecurityOpt&quot;: [],
            &quot;Tmpfs&quot;: {},
            &quot;UTSMode&quot;: &quot;private&quot;,
            &quot;UsernsMode&quot;: &quot;&quot;,
            &quot;ShmSize&quot;: 65536000,
            &quot;Runtime&quot;: &quot;oci&quot;,
            &quot;ConsoleSize&quot;: [
                0,
                0
            ],
            &quot;Isolation&quot;: &quot;&quot;,
            &quot;CpuShares&quot;: 0,
            &quot;Memory&quot;: 0,
            &quot;NanoCpus&quot;: 0,
            &quot;CgroupParent&quot;: &quot;user.slice&quot;,
            &quot;BlkioWeight&quot;: 0,
            &quot;BlkioWeightDevice&quot;: null,
            &quot;BlkioDeviceReadBps&quot;: null,
            &quot;BlkioDeviceWriteBps&quot;: null,
            &quot;BlkioDeviceReadIOps&quot;: null,
            &quot;BlkioDeviceWriteIOps&quot;: null,
            &quot;CpuPeriod&quot;: 0,
            &quot;CpuQuota&quot;: 0,
            &quot;CpuRealtimePeriod&quot;: 0,
            &quot;CpuRealtimeRuntime&quot;: 0,
            &quot;CpusetCpus&quot;: &quot;&quot;,
            &quot;CpusetMems&quot;: &quot;&quot;,
            &quot;Devices&quot;: [],
            &quot;DiskQuota&quot;: 0,
            &quot;KernelMemory&quot;: 0,
            &quot;MemoryReservation&quot;: 0,
            &quot;MemorySwap&quot;: 0,
            &quot;MemorySwappiness&quot;: 0,
            &quot;OomKillDisable&quot;: false,
            &quot;PidsLimit&quot;: 2048,
            &quot;Ulimits&quot;: [],
            &quot;CpuCount&quot;: 0,
            &quot;CpuPercent&quot;: 0,
            &quot;IOMaximumIOps&quot;: 0,
            &quot;IOMaximumBandwidth&quot;: 0,
            &quot;CgroupConf&quot;: null
        }
    }
]
</pre>

<p>Inspect the specified container for the Image Name it is based on.</p>

<pre>$ podman container inspect nervous_fermi --format &quot;{{.ImageName}}&quot;
registry.access.redhat.com/ubi8:latest
</pre>

<p>Inspect the specified container for the GraphDriver Name it is running with.</p>

<pre>$ podman container inspect foobar --format &quot;{{.GraphDriver.Name}}&quot;
overlay
</pre>

<p>Inspect the latest container created for its EffectiveCaps field. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>

<pre>$ podman container inspect --latest --format {{.EffectiveCaps}}
[CAP_CHOWN CAP_DAC_OVERRIDE CAP_FOWNER CAP_FSETID CAP_KILL CAP_NET_BIND_SERVICE CAP_SETFCAP CAP_SETGID CAP_SETPCAP CAP_SETUID]
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-container(1)</b>, <b>podman-inspect(1)</b></p>
 <h2>HISTORY</h2>
<p>Sep 2021, Originally compiled by Dan Walsh dwalsh@redhat.com ⟨mailto:dwalsh@redhat.com⟩</p>

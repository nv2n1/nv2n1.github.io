---

title: "docker-inspect(1)"
name: "docker-inspect"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-inspect/"
description: "docker-inspect – Return low-level information on Docker objects"
---

<p>docker-inspect – Return low-level information on Docker objects</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker inspect [OPTIONS] NAME|ID [NAME|ID...]</code></pre><h2>DESCRIPTION</h2>
<p>This displays the low-level information on Docker object(s) (e.g. container, image, volume,network, node, service, or task) identified by name or ID. By default, this will render all results in a JSON array. If the container and image have the same name, this will return container JSON for unspecified type. If a format is specified, the given template will be executed for each result.</p>

 <h2>EXAMPLES</h2>
<p>Get information about an image when image name conflicts with the container name, e.g. both image and container are named rhel7:</p>

<pre>$ docker inspect --type=image rhel7
[
{
 &quot;Id&quot;: &quot;fe01a428b9d9de35d29531e9994157978e8c48fa693e1bf1d221dffbbb67b170&quot;,
 &quot;Parent&quot;: &quot;10acc31def5d6f249b548e01e8ffbaccfd61af0240c17315a7ad393d022c5ca2&quot;,
 ....
}
]
</pre>
 <h2>Getting information on a container</h2>
<p>To get information on a container use its ID or instance name:</p>

<pre>$ docker inspect d2cc496561d6
[{
&quot;Id&quot;: &quot;d2cc496561d6d520cbc0236b4ba88c362c446a7619992123f11c809cded25b47&quot;,
&quot;Created&quot;: &quot;2015-06-08T16:18:02.505155285Z&quot;,
&quot;Path&quot;: &quot;bash&quot;,
&quot;Args&quot;: [],
&quot;State&quot;: {
    &quot;Running&quot;: false,
    &quot;Paused&quot;: false,
    &quot;Restarting&quot;: false,
    &quot;OOMKilled&quot;: false,
    &quot;Dead&quot;: false,
    &quot;Pid&quot;: 0,
    &quot;ExitCode&quot;: 0,
    &quot;Error&quot;: &quot;&quot;,
    &quot;StartedAt&quot;: &quot;2015-06-08T16:18:03.643865954Z&quot;,
    &quot;FinishedAt&quot;: &quot;2015-06-08T16:57:06.448552862Z&quot;
},
&quot;Image&quot;: &quot;ded7cd95e059788f2586a51c275a4f151653779d6a7f4dad77c2bd34601d94e4&quot;,
&quot;NetworkSettings&quot;: {
    &quot;Networks&quot;: {
        &quot;bridge&quot;: {
            &quot;NetworkID&quot;: &quot;7ea29fc1412292a2d7bba362f9253545fecdfa8ce9a6e37dd10ba8bee7129812&quot;,
            &quot;EndpointID&quot;: &quot;7587b82f0dada3656fda26588aee72630c6fab1536d36e394b2bfbcf898c971d&quot;,
            &quot;Gateway&quot;: &quot;172.17.0.1&quot;,
            &quot;IPAddress&quot;: &quot;172.17.0.2&quot;,
            &quot;IPPrefixLen&quot;: 16,
            &quot;IPv6Gateway&quot;: &quot;&quot;,
            &quot;GlobalIPv6Address&quot;: &quot;&quot;,
            &quot;GlobalIPv6PrefixLen&quot;: 0,
            &quot;MacAddress&quot;: &quot;02:42:ac:12:00:02&quot;
        }
    },
    &quot;Ports&quot;: {
        &quot;80/tcp&quot;: [
            {
                &quot;HostIp&quot;: &quot;0.0.0.0&quot;,
                &quot;HostPort&quot;: &quot;8080&quot;
            },
            {
                &quot;HostIp&quot;: &quot;::&quot;,
                &quot;HostPort&quot;: &quot;8080&quot;
            }
        ]
    },
    &quot;SandboxID&quot;: &quot;6b4851d1903e16dd6a567bd526553a86664361f31036eaaa2f8454d6f4611f6f&quot;,
    &quot;SandboxKey&quot;: &quot;/var/run/docker/netns/6b4851d1903e&quot;
},
&quot;ResolvConfPath&quot;: &quot;/var/lib/docker/containers/d2cc496561d6d520cbc0236b4ba88c362c446a7619992123f11c809cded25b47/resolv.conf&quot;,
&quot;HostnamePath&quot;: &quot;/var/lib/docker/containers/d2cc496561d6d520cbc0236b4ba88c362c446a7619992123f11c809cded25b47/hostname&quot;,
&quot;HostsPath&quot;: &quot;/var/lib/docker/containers/d2cc496561d6d520cbc0236b4ba88c362c446a7619992123f11c809cded25b47/hosts&quot;,
&quot;LogPath&quot;: &quot;/var/lib/docker/containers/d2cc496561d6d520cbc0236b4ba88c362c446a7619992123f11c809cded25b47/d2cc496561d6d520cbc0236b4ba88c362c446a7619992123f11c809cded25b47-json.log&quot;,
&quot;Name&quot;: &quot;/adoring_wozniak&quot;,
&quot;RestartCount&quot;: 0,
&quot;Driver&quot;: &quot;overlay2&quot;,
&quot;MountLabel&quot;: &quot;&quot;,
&quot;ProcessLabel&quot;: &quot;&quot;,
&quot;Mounts&quot;: [
  {
    &quot;Source&quot;: &quot;/data&quot;,
    &quot;Destination&quot;: &quot;/data&quot;,
    &quot;Mode&quot;: &quot;ro,Z&quot;,
    &quot;RW&quot;: false
    &quot;Propagation&quot;: &quot;&quot;
  }
],
&quot;AppArmorProfile&quot;: &quot;&quot;,
&quot;ExecIDs&quot;: null,
&quot;HostConfig&quot;: {
    &quot;Binds&quot;: null,
    &quot;ContainerIDFile&quot;: &quot;&quot;,
    &quot;Memory&quot;: 0,
    &quot;MemorySwap&quot;: 0,
    &quot;CpuShares&quot;: 0,
    &quot;CpuPeriod&quot;: 0,
    &quot;CpusetCpus&quot;: &quot;&quot;,
    &quot;CpusetMems&quot;: &quot;&quot;,
    &quot;CpuQuota&quot;: 0,
    &quot;BlkioWeight&quot;: 0,
    &quot;OomKillDisable&quot;: false,
    &quot;Privileged&quot;: false,
    &quot;PortBindings&quot;: {},
    &quot;Links&quot;: null,
    &quot;PublishAllPorts&quot;: false,
    &quot;Dns&quot;: null,
    &quot;DnsSearch&quot;: null,
    &quot;DnsOptions&quot;: null,
    &quot;ExtraHosts&quot;: null,
    &quot;VolumesFrom&quot;: null,
    &quot;Devices&quot;: [],
    &quot;NetworkMode&quot;: &quot;bridge&quot;,
    &quot;IpcMode&quot;: &quot;&quot;,
    &quot;PidMode&quot;: &quot;&quot;,
    &quot;UTSMode&quot;: &quot;&quot;,
    &quot;CapAdd&quot;: null,
    &quot;CapDrop&quot;: null,
    &quot;RestartPolicy&quot;: {
        &quot;Name&quot;: &quot;no&quot;,
        &quot;MaximumRetryCount&quot;: 0
    },
    &quot;SecurityOpt&quot;: null,
    &quot;ReadonlyRootfs&quot;: false,
    &quot;Ulimits&quot;: null,
    &quot;LogConfig&quot;: {
        &quot;Type&quot;: &quot;json-file&quot;,
        &quot;Config&quot;: {}
    },
    &quot;CgroupParent&quot;: &quot;&quot;
},
&quot;GraphDriver&quot;: {
    &quot;Data&quot;: {
        &quot;LowerDir&quot;: &quot;/var/lib/docker/overlay2/44b1d1f04db6b1b73a86f9a62678673bf5d16d9a6b62c13e859aa34a99cce5ea/diff:/var/lib/docker/overlay2/ef637181eb13e30e84b7382183364ed7fd7ff7be22d8bb87049e36b75fb89a86/diff:/var/lib/docker/overlay2/64fb0f850b1289cd09cbc3b077cab2c0f59a4f540c67f997b094fc3652b9b0d6/diff:/var/lib/docker/overlay2/68c4d1411addc2b2bd07e900ca3a059c9c5f9fa2607efd87d8d715a0080ed242/diff&quot;,
        &quot;MergedDir&quot;: &quot;/var/lib/docker/overlay2/c7846fe68c6f18247ab9b8672114dde9f506bc164081a895c465716eeb10f2bc/merged&quot;,
        &quot;UpperDir&quot;: &quot;/var/lib/docker/overlay2/c7846fe68c6f18247ab9b8672114dde9f506bc164081a895c465716eeb10f2bc/diff&quot;,
        &quot;WorkDir&quot;: &quot;/var/lib/docker/overlay2/c7846fe68c6f18247ab9b8672114dde9f506bc164081a895c465716eeb10f2bc/work&quot;
    },
    &quot;Name&quot;: &quot;overlay2&quot;
},
&quot;Config&quot;: {
    &quot;Hostname&quot;: &quot;d2cc496561d6&quot;,
    &quot;Domainname&quot;: &quot;&quot;,
    &quot;User&quot;: &quot;&quot;,
    &quot;AttachStdin&quot;: true,
    &quot;AttachStdout&quot;: true,
    &quot;AttachStderr&quot;: true,
    &quot;ExposedPorts&quot;: null,
    &quot;Tty&quot;: true,
    &quot;OpenStdin&quot;: true,
    &quot;StdinOnce&quot;: true,
    &quot;Env&quot;: null,
    &quot;Cmd&quot;: [
        &quot;bash&quot;
    ],
    &quot;Image&quot;: &quot;fedora&quot;,
    &quot;Volumes&quot;: null,
    &quot;VolumeDriver&quot;: &quot;&quot;,
    &quot;WorkingDir&quot;: &quot;&quot;,
    &quot;Entrypoint&quot;: null,
    &quot;NetworkDisabled&quot;: false,
    &quot;MacAddress&quot;: &quot;&quot;,
    &quot;OnBuild&quot;: null,
    &quot;Labels&quot;: {},
    &quot;Memory&quot;: 0,
    &quot;MemorySwap&quot;: 0,
    &quot;CpuShares&quot;: 0,
    &quot;Cpuset&quot;: &quot;&quot;,
    &quot;StopSignal&quot;: &quot;SIGTERM&quot;
}
}
]
</pre>
 <h2>Getting the IP address of a container instance</h2>
<p>To get the IP address of a container use:</p>

<pre>$ docker inspect --format='{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' d2cc496561d6
172.17.0.2
</pre>
 <h2>Listing all port bindings</h2>
<p>One can loop over arrays and maps in the results to produce simple text output:</p>

<pre>$ docker inspect --format='{{range $p, $conf := .NetworkSettings.Ports}} \
  {{$p}} -&gt; {{(index $conf 0).HostPort}} {{end}}' d2cc496561d6
  80/tcp -&gt; 80
</pre>

<p>You can get more information about how to write a Go template from: https://pkg.go.dev/text/template.</p>
 <h2>Getting size information on a container</h2>
<pre>$ docker inspect -s d2cc496561d6
[
{
....
&quot;SizeRw&quot;: 0,
&quot;SizeRootFs&quot;: 972,
....
}
]
</pre>
 <h2>Getting information on an image</h2>
<p>Use an image's ID or name (e.g., repository/name[:tag]) to get information about the image:</p>

<pre>docker inspect hello-world
[
    {
        &quot;Id&quot;: &quot;sha256:54e66cc1dd1fcb1c3c58bd8017914dbed8701e2d8c74d9262e26bd9cc1642d31&quot;,
        &quot;RepoTags&quot;: [
            &quot;hello-world:latest&quot;
        ],
        &quot;RepoDigests&quot;: [
            &quot;hello-world@sha256:54e66cc1dd1fcb1c3c58bd8017914dbed8701e2d8c74d9262e26bd9cc1642d31&quot;
        ],
        &quot;Parent&quot;: &quot;&quot;,
        &quot;Comment&quot;: &quot;buildkit.dockerfile.v0&quot;,
        &quot;Created&quot;: &quot;2025-08-08T19:05:17Z&quot;,
        &quot;DockerVersion&quot;: &quot;&quot;,
        &quot;Author&quot;: &quot;&quot;,
        &quot;Config&quot;: {
            &quot;Env&quot;: [
                &quot;PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin&quot;
            ],
            &quot;Cmd&quot;: [
                &quot;/hello&quot;
            ],
            &quot;WorkingDir&quot;: &quot;/&quot;
        },
        &quot;Architecture&quot;: &quot;arm64&quot;,
        &quot;Variant&quot;: &quot;v8&quot;,
        &quot;Os&quot;: &quot;linux&quot;,
        &quot;Size&quot;: 16963,
        &quot;RootFS&quot;: {
            &quot;Type&quot;: &quot;layers&quot;,
            &quot;Layers&quot;: [
                &quot;sha256:50163a6b11927e67829dd6ba5d5ba2b52fae0a17adb18c1967e24c13a62bfffa&quot;
            ]
        },
        &quot;Metadata&quot;: {
            &quot;LastTagTime&quot;: &quot;2025-09-30T14:06:24.148634215Z&quot;
        },
        &quot;Descriptor&quot;: {
            &quot;mediaType&quot;: &quot;application/vnd.oci.image.index.v1+json&quot;,
            &quot;digest&quot;: &quot;sha256:54e66cc1dd1fcb1c3c58bd8017914dbed8701e2d8c74d9262e26bd9cc1642d31&quot;,
            &quot;size&quot;: 12341
        }
    }
]
</pre>

 <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--format</b>=&quot;&quot; 	Format output using a custom template: 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

<p><b>-s</b>, <b>--size</b>[=false] 	Display total file sizes if the type is container</p>

<p><b>--type</b>=&quot;&quot; 	Only inspect objects of the given type</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b></p>

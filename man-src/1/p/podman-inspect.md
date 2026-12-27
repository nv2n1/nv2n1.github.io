---
title: "podman-inspect(1)"
name: "podman-inspect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-inspect/"
description: "podman-inspect – Display artifact, container, image, volume, network, or pod's configuration"
---

<p>podman-inspect – Display artifact, container, image, volume, network, or pod's configuration</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman inspect [options] name [...]</code></pre><h2>DESCRIPTION</h2>
<p>This displays the low-level information on artifacts, containers, and images identified by name or ID. By default, this renders all results in a JSON array. If the inspect type is all, the order of inspection is: containers, images, volumes, network, pods, artifacts. <br/> If a container has the same name as an image, then the container JSON is returned, and so on. <br/> If a format is specified, the given template is executed for each result.</p>

<p>For more inspection options, see also podman-artifact-inspect(1), podman-container-inspect(1), podman-image-inspect(1), podman-network-inspect(1), podman-pod-inspect(1), and podman-volume-inspect(1).</p>
 <h2>OPTIONS</h2> <h3><b>--format</b>, <b>-f</b>=<i>format</i></h3>
<p>Format the output using the given Go template. The keys of the returned JSON can be used as the values for the --format flag (see examples below).</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--size</b>, <b>-s</b></h3>
<p>In addition to normal output, display the total file size if the type is a container.</p>
 <h3><b>--type</b>, <b>-t</b>=<i>type</i></h3>
<p>Return JSON for the specified type. Type can be 'artifact', 'container', 'image', 'volume', 'network', 'pod', or 'all' (default: all) (Only meaningful when invoked as <i>podman inspect</i>)</p>
 <h2>EXAMPLES</h2>
<p>Inspect the fedora image:</p>

<pre># podman inspect fedora
[
    {
        &quot;Id&quot;: &quot;f0858ad3febdf45bb2e5501cb459affffacef081f79eaa436085c3b6d9bd46ca&quot;,
        &quot;Digest&quot;: &quot;sha256:d4f7df6b691d61af6cee7328f82f1d8afdef63bc38f58516858ae3045083924a&quot;,
        &quot;RepoTags&quot;: [
            &quot;docker.io/library/fedora:latest&quot;
        ],
        &quot;RepoDigests&quot;: [
            &quot;docker.io/library/fedora@sha256:8fa60b88e2a7eac8460b9c0104b877f1aa0cea7fbc03c701b7e545dacccfb433&quot;,
            &quot;docker.io/library/fedora@sha256:d4f7df6b691d61af6cee7328f82f1d8afdef63bc38f58516858ae3045083924a&quot;
        ],
        &quot;Parent&quot;: &quot;&quot;,
        &quot;Comment&quot;: &quot;&quot;,
        &quot;Created&quot;: &quot;2019-10-29T03:23:37.695123423Z&quot;,
        &quot;Config&quot;: {
            &quot;Env&quot;: [
                &quot;PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin&quot;,
                &quot;DISTTAG=f31-updates-candidatecontainer&quot;,
                &quot;FGC=f31-updates-candidate&quot;,
                &quot;FBR=f31-updates-candidate&quot;
            ],
            &quot;Cmd&quot;: [
                &quot;/bin/bash&quot;
            ],
            &quot;Labels&quot;: {
                &quot;maintainer&quot;: &quot;Clement Verna \u003ccverna@fedoraproject.org\u003e&quot;
            }
        },
        &quot;Version&quot;: &quot;18.06.1-ce&quot;,
        &quot;Author&quot;: &quot;&quot;,
        &quot;Architecture&quot;: &quot;amd64&quot;,
        &quot;Os&quot;: &quot;linux&quot;,
        &quot;Size&quot;: 201096840,
        &quot;VirtualSize&quot;: 201096840,
        &quot;GraphDriver&quot;: {
            &quot;Name&quot;: &quot;overlay&quot;,
            &quot;Data&quot;: {
                &quot;UpperDir&quot;: &quot;/home/user/.local/share/containers/storage/overlay/2ae3cee18c8ef9e0d448649747dab81c4f1ca2714a8c4550eff49574cab262c9/diff&quot;,
                &quot;WorkDir&quot;: &quot;/home/user/.local/share/containers/storage/overlay/2ae3cee18c8ef9e0d448649747dab81c4f1ca2714a8c4550eff49574cab262c9/work&quot;
            }
        },
        &quot;RootFS&quot;: {
            &quot;Type&quot;: &quot;layers&quot;,
            &quot;Layers&quot;: [
                &quot;sha256:2ae3cee18c8ef9e0d448649747dab81c4f1ca2714a8c4550eff49574cab262c9&quot;
            ]
        },
        &quot;Labels&quot;: {
            &quot;maintainer&quot;: &quot;Clement Verna \u003ccverna@fedoraproject.org\u003e&quot;
        },
        &quot;Annotations&quot;: {},
        &quot;ManifestType&quot;: &quot;application/vnd.docker.distribution.manifest.v2+json&quot;,
        &quot;User&quot;: &quot;&quot;,
        &quot;History&quot;: [
            {
                &quot;created&quot;: &quot;2019-01-16T21:21:55.569693599Z&quot;,
                &quot;created_by&quot;: &quot;/bin/sh -c #(nop)  LABEL maintainer=Clement Verna \u003ccverna@fedoraproject.org\u003e&quot;,
                &quot;empty_layer&quot;: true
            },
            {
                &quot;created&quot;: &quot;2019-09-27T21:21:07.784469821Z&quot;,
                &quot;created_by&quot;: &quot;/bin/sh -c #(nop)  ENV DISTTAG=f31-updates-candidatecontainer FGC=f31-updates-candidate FBR=f31-updates-candidate&quot;,
                &quot;empty_layer&quot;: true
            },
            {
                &quot;created&quot;: &quot;2019-10-29T03:23:37.355187998Z&quot;,
                &quot;created_by&quot;: &quot;/bin/sh -c #(nop) ADD file:298f828afc880ccde9205fc4418435d5e696ad165e283f0530d0b1a74326d6dc in / &quot;
            },
            {
                &quot;created&quot;: &quot;2019-10-29T03:23:37.695123423Z&quot;,
                &quot;created_by&quot;: &quot;/bin/sh -c #(nop)  CMD [\&quot;/bin/bash\&quot;]&quot;,
                &quot;empty_layer&quot;: true
            }
        ],
        &quot;NamesHistory&quot;: []
    }
]
</pre>

<p>Inspect the specified image with the <b>ImageName</b> format specifier:</p>

<pre># podman inspect a04 --format &quot;{{.ImageName}}&quot;
fedora
</pre>

<p>Inspect the specified image for <b>GraphDriver</b> format specifier:</p>

<pre># podman inspect a04 --format &quot;{{.GraphDriver.Name}}&quot;
overlay
</pre>

<p>Inspect the specified image for its <b>Size</b> format specifier:</p>

<pre># podman image inspect --format &quot;size: {{.Size}}&quot; alpine
size:   4405240
</pre>

<p>Inspect the latest container created for <b>EffectiveCaps</b> format specifier. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines):</p>

<pre>podman container inspect --latest --format {{.EffectiveCaps}}
[CAP_CHOWN CAP_DAC_OVERRIDE CAP_FSETID CAP_FOWNER CAP_SETGID CAP_SETUID CAP_SETFCAP CAP_SETPCAP CAP_NET_BIND_SERVICE CAP_KILL]
</pre>

<p>Inspect the specified pod for the <b>Name</b> format specifier:</p>

<pre># podman inspect myPod --type pod --format &quot;{{.Name}}&quot;
myPod
</pre>

<p>Inspect the specified volume for the <b>Name</b> format specifier:</p>

<pre># podman inspect myVolume --type volume --format &quot;{{.Name}}&quot;
myVolume
</pre>

<p>Inspect the specified network for the <b>Name</b> format specifier:</p>

<pre># podman inspect nyNetwork --type network --format &quot;{{.name}}&quot;
myNetwork
</pre>

<p>Inspect the specified artifact:</p>

<pre># podman inspect quay.io/myimage/myartifact:latest --type artifact
{
    &quot;Manifest&quot;: {
        &quot;schemaVersion&quot;: 2,
        &quot;mediaType&quot;: &quot;application/vnd.oci.image.manifest.v1+json&quot;,
        ...
    },
    &quot;Name&quot;: &quot;quay.io/myimage/myartifact:latest&quot;,
    &quot;Digest&quot;: &quot;sha256:...&quot;
}
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-artifact-inspect(1)</b>, <b>podman-container-inspect(1)</b>, <b>podman-image-inspect(1)</b>, <b>podman-network-inspect(1)</b>, <b>podman-pod-inspect(1)</b>, <b>podman-volume-inspect(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2017, Originally compiled by Dan Walsh dwalsh@redhat.com ⟨mailto:dwalsh@redhat.com⟩</p>

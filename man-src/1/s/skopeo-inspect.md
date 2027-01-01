---
title: "skopeo-inspect(1)"
name: "skopeo-inspect"
section: "1"
letter: "s"
url: "/docs/linux/man/1-skopeo-inspect/"
description: "skopeo-inspect – Return low-level information about image-name in a registry."
---

<p>skopeo-inspect – Return low-level information about <i>image-name</i> in a registry.</p>
 <h2>SYNOPSIS</h2>
<pre><code>skopeo inspect [options] image-name</code></pre><h2>DESCRIPTION</h2>
<p>Return low-level information about <i>image-name</i> in a registry. See <a href="/docs/linux/man/1-skopeo/">skopeo</a>(1) for the format of <i>image-name</i>.</p>

<p>The default output includes data from various sources: user input (<b>Name</b>), the remote repository, if any (<b>RepoTags</b>), the top-level manifest (<b>Digest</b>), and a per-architecture/OS image matching the current run-time environment (most other values). To see values for a different architecture/OS, use the <b>--override-os</b> / <b>--override-arch</b> options documented in <a href="/docs/linux/man/1-skopeo/">skopeo</a>(1).</p>
 <h2>OPTIONS</h2>
<p>See also <a href="/docs/linux/man/1-skopeo/">skopeo</a>(1) for options placed before the subcommand name.</p>

<p><b>--authfile</b> <i>path</i></p>

<p>Path of the primary registry credentials file. On Linux, the default is ${XDG_RUNTIME_DIR}/containers/auth.json. See <b><a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a></b>(5) for more details about the credential search mechanism and defaults on other platforms.</p>

<p>Use <b>skopeo login</b> to manage the credentials.</p>

<p>The default value of this option is read from the <b>REGISTRY\_AUTH\_FILE</b> environment variable.</p>

<p><b>--cert-dir</b> <i>path</i></p>

<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry.</p>

<p><b>--config</b></p>

<p>Output configuration in OCI format, default is to format in JSON format.</p>

<p><b>--creds</b> <i>username[:password]</i></p>

<p>Username and password for accessing the registry.</p>

<p><b>--daemon-host</b> <i>host</i></p>

<p>Use docker daemon host at <i>host</i> (<b>docker-daemon:</b> transport only)</p>

<p><b>--format</b>, <b>-f</b>=<i>format</i></p>

<p>Format the output using the given Go template. The keys of the returned JSON can be used as the values for the --format flag (see examples below). Supports the Go templating functions available at https://pkg.go.dev/github.com/containers/common/pkg/report#hdr-Template_Functions</p>

<p><b>--help</b>, <b>-h</b></p>

<p>Print usage statement</p>

<p><b>--no-creds</b></p>

<p>Access the registry anonymously.</p>

<p><b>--raw</b></p>

<p>Output raw manifest or config data depending on --config option. The --format option is not supported with --raw option.</p>

<p><b>--registry-token</b> <i>Bearer token</i></p>

<p>Registry token for accessing the registry.</p>

<p><b>--retry-times</b></p>

<p>The number of times to retry. By default, no retries are attempted.</p>

<p><b>--retry-delay</b></p>

<p>Fixed delay between retries. If not set (or set to 0s), retry wait time will be exponentially increased based on the number of failed attempts.</p>

<p><b>--shared-blob-dir</b> <i>directory</i></p>

<p>Directory to use to share blobs across OCI repositories.</p>

<p><b>--tls-verify</b>=<i>bool</i></p>

<p>Require HTTPS and verify certificates when talking to the container registry or daemon. Default to registry.conf setting.</p>

<p><b>--username</b></p>

<p>The username to access the registry.</p>

<p><b>--password</b></p>

<p>The password to access the registry.</p>

<p><b>--no-tags</b>, <b>-n</b></p>

<p>Do not list the available tags from the repository in the output. When <b>true</b>, the <b>RepoTags</b> array will be empty. Defaults to <b>false</b>, which includes all available tags.</p>
 <h2>EXAMPLES</h2>
<p>To review information for the image fedora from the docker.io registry:</p>

<pre>$ skopeo inspect docker://docker.io/fedora
{
    &quot;Name&quot;: &quot;docker.io/library/fedora&quot;,
    &quot;Digest&quot;: &quot;sha256:f99efcddc4dd6736d8a88cc1ab6722098ec1d77dbf7aed9a7a514fc997ca08e0&quot;,
    &quot;RepoTags&quot;: [
        &quot;20&quot;,
        &quot;21&quot;,
        &quot;...&quot;
    ],
    &quot;Created&quot;: &quot;2022-11-16T07:26:42.618327645Z&quot;,
    &quot;DockerVersion&quot;: &quot;20.10.12&quot;,
    &quot;Labels&quot;: {
        &quot;maintainer&quot;: &quot;Clement Verna \u003ccverna@fedoraproject.org\u003e&quot;
    },
    &quot;Architecture&quot;: &quot;amd64&quot;,
    &quot;Os&quot;: &quot;linux&quot;,
    &quot;Layers&quot;: [
        &quot;sha256:cb8b1ed77979b894115a983f391465651aa7eb3edd036be4b508eea47271eb93&quot;
    ],
    &quot;LayersData&quot;: [
        {
            &quot;MIMEType&quot;: &quot;application/vnd.docker.image.rootfs.diff.tar.gzip&quot;,
            &quot;Digest&quot;: &quot;sha256:cb8b1ed77979b894115a983f391465651aa7eb3edd036be4b508eea47271eb93&quot;,
            &quot;Size&quot;: 65990920,
            &quot;Annotations&quot;: null
        }
    ],
    &quot;Env&quot;: [
        &quot;PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin&quot;,
        &quot;DISTTAG=f37container&quot;,
        &quot;FGC=f37&quot;,
        &quot;FBR=f37&quot;
    ]
}
</pre>

<p>To inspect python from the docker.io registry and not show the available tags:</p>

<pre>$ skopeo inspect --no-tags docker://docker.io/library/python
{
    &quot;Name&quot;: &quot;docker.io/library/python&quot;,
    &quot;Digest&quot;: &quot;sha256:10fc14aa6ae69f69e4c953cffd9b0964843d8c163950491d2138af891377bc1d&quot;,
    &quot;RepoTags&quot;: [],
    &quot;Created&quot;: &quot;2022-11-16T06:55:28.566254104Z&quot;,
    &quot;DockerVersion&quot;: &quot;20.10.12&quot;,
    &quot;Labels&quot;: null,
    &quot;Architecture&quot;: &quot;amd64&quot;,
    &quot;Os&quot;: &quot;linux&quot;,
    &quot;Layers&quot;: [
        &quot;sha256:a8ca11554fce00d9177da2d76307bdc06df7faeb84529755c648ac4886192ed1&quot;,
        &quot;sha256:e4e46864aba2e62ba7c75965e4aa33ec856ee1b1074dda6b478101c577b63abd&quot;,
        &quot;...&quot;
    ],
    &quot;LayersData&quot;: [
        {
            &quot;MIMEType&quot;: &quot;application/vnd.docker.image.rootfs.diff.tar.gzip&quot;,
            &quot;Digest&quot;: &quot;sha256:a8ca11554fce00d9177da2d76307bdc06df7faeb84529755c648ac4886192ed1&quot;,
            &quot;Size&quot;: 55038615,
            &quot;Annotations&quot;: null
        },
        {
            &quot;MIMEType&quot;: &quot;application/vnd.docker.image.rootfs.diff.tar.gzip&quot;,
            &quot;Digest&quot;: &quot;sha256:e4e46864aba2e62ba7c75965e4aa33ec856ee1b1074dda6b478101c577b63abd&quot;,
            &quot;Size&quot;: 5164893,
            &quot;Annotations&quot;: null
        },
        &quot;...&quot;
    ],
    &quot;Env&quot;: [
        &quot;PATH=/usr/local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin&quot;,
        &quot;LANG=C.UTF-8&quot;,
        &quot;...&quot;,
    ]
}
</pre>

<pre>$ /bin/skopeo inspect --config docker://registry.fedoraproject.org/fedora --format &quot;{{ .Architecture }}&quot;
amd64
</pre>

<pre>$ /bin/skopeo inspect --format '{{ .Env }}' docker://registry.access.redhat.com/ubi8
[PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin container=oci]
</pre>

 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-skopeo/">skopeo</a>(1), skopeo-login(1), <a href="/docs/linux/man/1-docker-login/">docker-login</a>(1), <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5)</p>
 <h2>AUTHORS</h2>
<p>Antonio Murdaca runcom@redhat.com ⟨mailto:runcom@redhat.com⟩, Miloslav Trmac mitr@redhat.com ⟨mailto:mitr@redhat.com⟩, Jhon Honce jhonce@redhat.com ⟨mailto:jhonce@redhat.com⟩</p>

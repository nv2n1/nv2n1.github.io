---
title: "umoci-stat(1)"
name: "umoci-stat"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umoci-stat/"
description: "umoci stat – Display status information about an image tag"
---

<p>Aleksa Sarai OCTOBER 2025</p> <h2>NAME</h2>
<p>umoci stat - Display status information about an image tag</p>

 <h2>SYNOPSIS</h2>
<pre><code>umoci stat --image=image[:tag] [--json]</code></pre><h2>DESCRIPTION</h2>
<p>Generates various pieces of status information about an image tag, including the history of the image.</p>

<p><b>WARNING</b>: Do not depend on the output of this tool. Previously we recommended the use of <b>--json</b> as the &quot;stable&quot; interface but this interface will be reworked in future.</p>

 <h2>OPTIONS</h2>
<p>The global options are defined in <b>umoci</b>(1).</p>

<p><b>--image</b>=<i>image</i>[:<i>tag</i>] <br/> The OCI image tag to display information about. <i>image</i> must be a path to a <br/> valid OCI image and <i>tag</i> must be a valid tag in the image. If <i>tag</i> is not <br/> provided it defaults to &quot;latest&quot;.</p>

<p><b>--json</b> <br/> Output the status information as a JSON encoded blob.</p>

 <h2>FORMAT</h2>
<p>The format of the <b>--json</b> blob is as follows. Many of these fields come from the OCI image specification ⟨https://github.com/opencontainers/image-spec⟩.</p>

<pre>{
  # This is the manifest blob of the image.
  &quot;manifest&quot;: {
    &quot;descriptor&quot;: &lt;descriptor of manifest blob&gt;,
    &quot;blob&quot;: &lt;raw manifest blob&gt;
  },
  # This is the configuration blob of the image.
  &quot;config&quot;: {
    &quot;descriptor&quot;: &lt;descriptor of config blob&gt;,
    &quot;blob&quot;: &lt;raw config blob&gt;
  },
  # This is the set of history entries for the image.
  &quot;history&quot;: [
    {
      &quot;layer&quot;:       &lt;descriptor&gt;, # null if empty_layer is true
      &quot;diff_id&quot;:     &lt;diffid&gt;,
      &quot;created&quot;:     &lt;created&gt;,
      &quot;created_by&quot;:  &lt;created_by&gt;,
      &quot;author&quot;:      &lt;author&gt;,
      &quot;empty_layer&quot;: &lt;empty_layer&gt;
    }...
  ]
}
</pre>

<p>In future versions of <b>umoci</b>(1) there may be extra fields added to the above structure. However, the currently defined fields will always be set (until a backwards-incompatible release is made).</p>

 <h2>EXAMPLE</h2>
<p>The following gets information about an image downloaded from a <b><a href="/docs/linux/man/1-docker/">docker</a></b>(1) registry using <b><a href="/docs/linux/man/1-skopeo/">skopeo</a></b>(1).</p>

<pre>% skopeo copy docker://registry.opensuse.org/opensuse/tumbleweed:latest oci:image:latest
% umoci stat --image image
== MANIFEST ==
Schema Version: 2
Media Type: application/vnd.oci.image.manifest.v1+json
Config:
        Descriptor:
                Media Type: application/vnd.oci.image.config.v1+json
                Digest: sha256:d06b5a49f4d4b8f5f39c1a6d798c7b2b1611747d5a1ee3bcfb5dc48d1b52f1e1
                Size: 2.175kB
Layers:
        Descriptor:
                Media Type: application/vnd.oci.image.layer.v1.tar+gzip
                Digest: sha256:34198bffb2664ac16017024a9f8e3e29e73efd98137894d033d41e308728ae56
                Size: 38.82MB
Descriptor:
        Media Type: application/vnd.oci.image.manifest.v1+json
        Digest: sha256:cc559b926ba5cccd0d95058279dd0120588576c64ba6667f2221bc554b9f0621
        Size: 407B
        Annotations:
                org.opencontainers.image.ref.name: latest
== CONFIG ==
Created: 2025-10-14T07:39:53Z
Author: &quot;Fabian Vogt &lt;fvogt@suse.com&gt;&quot;
Platform:
        OS: linux
        Architecture: amd64
Image Config:
        User: &quot;&quot;
        Command:
                /bin/bash
        Labels:
                org.openbuildservice.disturl: obs://build.opensuse.org/openSUSE:Factory/images/06574e385a3d2455c90f69f65ffa3e80-opensuse-tumbleweed-image:docker
                org.opencontainers.image.created: 2025-10-14T07:39:47.127067859Z
                org.opencontainers.image.description: &quot;Image containing a minimal environment for containers based on openSUSE Tumbleweed.&quot;
                org.opencontainers.image.source: https://build.opensuse.org/package/show/openSUSE:Factory/opensuse-tumbleweed-image?rev=06574e385a3d2455c90f69f65ffa3e80
                org.opencontainers.image.title: &quot;openSUSE Tumbleweed Base Container&quot;
                org.opencontainers.image.url: https://www.opensuse.org
                org.opencontainers.image.vendor: &quot;openSUSE Project&quot;
                org.opencontainers.image.version: 20251013.34.298
                org.opensuse.base.created: 2025-10-14T07:39:47.127067859Z
                org.opensuse.base.description: &quot;Image containing a minimal environment for containers based on openSUSE Tumbleweed.&quot;
                org.opensuse.base.disturl: obs://build.opensuse.org/openSUSE:Factory/images/06574e385a3d2455c90f69f65ffa3e80-opensuse-tumbleweed-image:docker
                org.opensuse.base.lifecycle-url: https://en.opensuse.org/Lifetime
                org.opensuse.base.reference: registry.opensuse.org/opensuse/tumbleweed:20251013.34.298
                org.opensuse.base.source: https://build.opensuse.org/package/show/openSUSE:Factory/opensuse-tumbleweed-image?rev=06574e385a3d2455c90f69f65ffa3e80
                org.opensuse.base.title: &quot;openSUSE Tumbleweed Base Container&quot;
                org.opensuse.base.url: https://www.opensuse.org
                org.opensuse.base.vendor: &quot;openSUSE Project&quot;
                org.opensuse.base.version: 20251013.34.298
                org.opensuse.lifecycle-url: https://en.opensuse.org/Lifetime
                org.opensuse.reference: registry.opensuse.org/opensuse/tumbleweed:20251013.34.298
Descriptor:
        Media Type: application/vnd.oci.image.config.v1+json
        Digest: sha256:d06b5a49f4d4b8f5f39c1a6d798c7b2b1611747d5a1ee3bcfb5dc48d1b52f1e1
        Size: 2.175kB
== HISTORY ==
LAYER                                                                   CREATED              CREATED BY   SIZE    COMMENT
sha256:34198bffb2664ac16017024a9f8e3e29e73efd98137894d033d41e308728ae56 2025-10-14T07:39:53Z KIWI 10.2.32 38.82MB openSUSE Tumbleweed 20251013 Base Container
</pre>

 <h2>SEE ALSO</h2>
<p><b>umoci</b>(1)</p>

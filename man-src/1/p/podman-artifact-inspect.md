---
title: "podman-artifact-inspect(1)"
name: "podman-artifact-inspect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-artifact-inspect/"
description: "podman-artifact-inspect – Inspect an OCI artifact"
---

<p>podman-artifact-inspect – Inspect an OCI artifact</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman artifact inspect name</code></pre><h2>DESCRIPTION</h2>
<p>Inspect an artifact in the local store and output the results in JSON format. The artifact can be referred to with either:</p>
<dl> 
<dt> 1.</dt> 
<dd>Fully qualified artifact name</dd> 
<dt> 2.</dt> 
<dd>Full or partial digest of the artifact's manifest  </dd>
</dl>
<p>The inspect output includes the artifact manifest with annotations. All artifacts automatically include a creation timestamp in the <b>org.opencontainers.image.created</b> annotation using RFC3339Nano format, showing when the artifact was initially created.</p>
 <h2>OPTIONS</h2> <h3><b>--format</b>, <b>-f</b>=<i>format</i></h3>
<p>Format the output using the given Go template. The keys of the returned JSON can be used as the values for the --format flag (see examples below).</p>

<p>Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Artifact ...</td> <td>Artifact details (nested struct)</td> </tr> <tr> <td>.Digest</td> <td>Artifact digest (sha256:+64-char hash)</td> </tr> <tr> <td>.Manifest ...</td> <td>Artifact manifest details (struct)</td> </tr> <tr> <td>.Name</td> <td>Artifact name (string)</td> </tr> <tr> <td>.TotalSizeBytes</td> <td>Total Size of the artifact in bytes</td> </tr>
</table>
 <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h2>EXAMPLES</h2>
<p>Inspect an OCI image in the local store.</p>

<pre>$ podman artifact inspect quay.io/myartifact/mytxt:latest
{
     &quot;Manifest&quot;: {
          &quot;schemaVersion&quot;: 2,
          &quot;mediaType&quot;: &quot;application/vnd.oci.image.manifest.v1+json&quot;,
          &quot;config&quot;: {
               &quot;mediaType&quot;: &quot;application/vnd.oci.empty.v1+json&quot;,
               &quot;digest&quot;: &quot;sha256:44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a&quot;,
               &quot;size&quot;: 2,
               &quot;data&quot;: &quot;e30=&quot;
          },
          &quot;layers&quot;: [
               {
                    &quot;mediaType&quot;: &quot;text/plain; charset=utf-8&quot;,
                    &quot;digest&quot;: &quot;sha256:f2ca1bb6c7e907d06dafe4687e579fce76b37e4e93b7605022da52e6ccc26fd2&quot;,
                    &quot;size&quot;: 5,
                    &quot;annotations&quot;: {
                         &quot;org.opencontainers.image.title&quot;: &quot;foobar.txt&quot;
                    }
               }
          ]
     },
     &quot;Name&quot;: &quot;quay.io/myartifact/mytxt:latest&quot;,
     &quot;Digest&quot;: &quot;sha256:6c28fa07a5b0a1cee29862c1f6ea38a66df982495b14da2c052427eb628ed8c6&quot;
}
</pre>

<p>Inspect artifact digest for the specified artifact:</p>

<pre>$ podman artifact inspect quay.io/myartifact/mytxt:latest --format {{.Digest}}
sha256:6c28fa07a5b0a1cee29862c1f6ea38a66df982495b14da2c052427eb628ed8c6
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-artifact(1)</b></p>
 <h2>HISTORY</h2>
<p>Sept 2024, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>

---
title: "skopeo-manifest-digest(1)"
name: "skopeo-manifest-digest"
section: "1"
letter: "s"
url: "/docs/linux/man/1-skopeo-manifest-digest/"
description: "skopeo-manifest-digest – Compute a manifest digest for a manifest-file and write it to standard output."
---

<p>skopeo-manifest-digest – Compute a manifest digest for a manifest-file and write it to standard output.</p>
 <h2>SYNOPSIS</h2>
<pre><code>skopeo manifest-digest manifest-file</code></pre><h2>DESCRIPTION</h2>
<p>Compute a manifest digest of <i>manifest-file</i> and write it to standard output.</p>
 <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>

<p>Print usage statement</p>
 <h2>EXAMPLES</h2>
<pre>$ skopeo manifest-digest manifest.json
sha256:a59906e33509d14c036c8678d687bd4eec81ed7c4b8ce907b888c607f6a1e0e6
</pre>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-skopeo/">skopeo</a>(1)</p>
 <h2>AUTHORS</h2>
<p>Antonio Murdaca runcom@redhat.com ⟨mailto:runcom@redhat.com⟩, Miloslav Trmac mitr@redhat.com ⟨mailto:mitr@redhat.com⟩, Jhon Honce jhonce@redhat.com ⟨mailto:jhonce@redhat.com⟩</p>

---
title: "oci-image-tool-unpack(1)"
name: "oci-image-tool-unpack"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oci-image-tool-unpack/"
description: "oci-image-tool unpack – Unpack an image or image source layout"
---

<p>OCI Community JULY 2016</p> <h2>NAME</h2>
<p>oci-image-tool unpack - Unpack an image or image source layout</p>

 <h2>SYNOPSIS</h2>
<pre><code>oci-image-tool unpack [src] [dest] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>oci-image-tool unpack</b> validates an application/vnd.oci.image.manifest.v1+json and unpacks its layered filesystem to <b>dest</b>.</p>

 <h2>OPTIONS</h2>
<p><b>--help</b> <br/> Print usage statement</p>

<p><b>--ref</b>=[] <br/> Specify the search criteria for the validated reference, format is A=B. <br/> Reference should point to a manifest or index. <br/> e.g. --ref name=v1.0 --ref platform.os=latest <br/> Only support <b>name</b>, <b>platform.os</b> and <b>digest</b> three cases.</p>

<p><b>--type</b>=&quot;&quot; <br/> Type of the file to unpack. If unset, oci-image-tool will try to auto-detect the type. One of &quot;imageLayout,image,imageZip&quot;</p>

<p><b>--platform</b>=&quot;&quot; <br/> Specify the os and architecture of the manifest, format is OS:Architecture. <br/> e.g. --platform linux:amd64 <br/> Only applicable if reftype is index.</p>

 <h2>EXAMPLES</h2>
<pre>$ skopeo copy docker://busybox oci:busybox-oci:latest
$ mkdir busybox-bundle
$ oci-image-tool unpack --ref name=latest busybox-oci busybox-bundle
$ tree busybox-bundle
busybox-bundle
├── bin
│   ├── [
│   ├── [[
│   ├── acpid
│   ├── addgroup
│   ├── add-shell
│   ├── adduser
│   ├── adjtimex
│   ├── ar
│   ├── arp
│   ├── arping
│   ├── ash
[...]
</pre>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-skopeo/">skopeo</a></b>(1)</p>

 <h2>HISTORY</h2>
<p>Sept 2016, Originally compiled by Antonio Murdaca (runcom at redhat dot com)</p>

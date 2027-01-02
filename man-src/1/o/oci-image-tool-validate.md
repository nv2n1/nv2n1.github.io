---
title: "oci-image-tool-validate(1)"
name: "oci-image-tool-validate"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oci-image-tool-validate/"
description: "oci-image-tool validate – Validate one or more image files"
---

<p>OCI Community JULY 2016</p> <h2>NAME</h2>
<p>oci-image-tool validate - Validate one or more image files</p>

 <h2>SYNOPSIS</h2>
<pre><code>oci-image-tool validate FILE... [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>oci-image-tool validate</b> validates the given file(s) against the OCI image specification.</p>

 <h2>OPTIONS</h2>
<p><b>--help</b> <br/> Print usage statement</p>

<p><b>--ref</b>=[] <br/> Specify the search criteria for the validated reference, format is A=B. <br/> Reference should point to a manifest or index. <br/> e.g. --ref name=v1.0 --ref platform.os=latest <br/> Only support <b>name</b>, <b>platform.os</b> and <b>digest</b> three cases. <br/> Only applicable if type is image.</p>

<p><b>--type</b>=&quot;&quot; <br/> Type of the file to validate. One of &quot;image,manifest,imageIndex,config&quot;</p>

 <h2>EXAMPLES</h2>
<pre>$ skopeo copy docker://busybox oci:busybox-oci:latest
$ oci-image-tool validate --type image --ref name=latest busybox-oci
busybox-oci: OK
</pre>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-skopeo/">skopeo</a></b>(1)</p>

 <h2>HISTORY</h2>
<p>Sept 2016, Originally compiled by Antonio Murdaca (runcom at redhat dot com)</p>

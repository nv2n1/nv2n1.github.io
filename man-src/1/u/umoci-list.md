---
title: "umoci-list(1)"
name: "umoci-list"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umoci-list/"
description: "umoci list – List tags in an OCI layout"
---

<p>Aleksa Sarai DECEMBER 2016</p> <h2>NAME</h2>
<p>umoci list - List tags in an OCI layout</p>

 <h2>SYNOPSIS</h2>
<p>umoci list --layout=layout</p><p>umoci ls --layout=layout</p><h2>DESCRIPTION</h2>
<p>Gets the list of tags defined in an OCI layout, with one tag name per line. The output order is not defined.</p>

 <h2>OPTIONS</h2>
<p><b>--layout</b>=<i>layout</i> <br/> The OCI image layout to get the list of tags from. <i>layout</i> must be a path to <br/> a valid OCI layout.</p>

 <h2>EXAMPLE</h2>
<p>The following lists the set of tags in a layout copied from a <b><a href="/docs/linux/man/1-docker/">docker</a></b>(1) registry using <b><a href="/docs/linux/man/1-skopeo/">skopeo</a></b>(1).</p>

<pre>% skopeo copy docker://opensuse/amd64:42.1 oci:ocidir:42.1
% skopeo copy docker://opensuse/amd64:42.2 oci:ocidir:42.2
% skopeo copy docker://opensuse/amd64:latest oci:ocidir:latest
% umoci ls --layout ocidir
42.1
42.2
latest
</pre>

 <h2>SEE ALSO</h2>
<p><b>umoci</b>(1), <b>umoci-stat</b>(1)</p>

---
title: "buildah-info(1)"
name: "buildah-info"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-info/"
description: "buildah-info – Display Buildah system information."
---

<p>buildah-info – Display Buildah system information.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah info [options]</code></pre><h2>DESCRIPTION</h2>
<p>The information displayed pertains to the host and current storage statistics which is useful when reporting issues.</p>
 <h2>OPTIONS</h2>
<p><b>--debug</b>, <b>-d</b></p>

<p>Show additional information.</p>

<p><b>--format</b> <i>template</i></p>

<p>Use <i>template</i> as a Go template when formatting the output.</p>
 <h2>EXAMPLE</h2>
<p>Run buildah info response:</p>

<pre>$ buildah info
{
    &quot;host&quot;: {
        &quot;Distribution&quot;: {
            &quot;distribution&quot;: &quot;ubuntu&quot;,
            &quot;version&quot;: &quot;18.04&quot;
        },
        &quot;MemTotal&quot;: 16702980096,
        &quot;MemFree&quot;: 309428224,
        &quot;SwapFree&quot;: 2146693120,
        &quot;SwapTotal&quot;: 2147479552,
        &quot;arch&quot;: &quot;amd64&quot;,
        &quot;cpus&quot;: 4,
        &quot;hostname&quot;: &quot;localhost.localdomain&quot;,
        &quot;kernel&quot;: &quot;4.15.0-36-generic&quot;,
        &quot;os&quot;: &quot;linux&quot;,
        &quot;rootless&quot;: false,
        &quot;uptime&quot;: &quot;91h 30m 59.9s (Approximately 3.79 days)&quot;
    },
    &quot;store&quot;: {
        &quot;ContainerStore&quot;: {
            &quot;number&quot;: 2
        },
        &quot;GraphDriverName&quot;: &quot;overlay&quot;,
        &quot;GraphOptions&quot;: [
            &quot;overlay.override_kernel_check=true&quot;
        ],
        &quot;GraphRoot&quot;: &quot;/var/lib/containers/storage&quot;,
        &quot;GraphStatus&quot;: {
            &quot;Backing Filesystem&quot;: &quot;extfs&quot;,
            &quot;Native Overlay Diff&quot;: &quot;true&quot;,
            &quot;Supports d_type&quot;: &quot;true&quot;
        },
        &quot;ImageStore&quot;: {
            &quot;number&quot;: 1
        },
        &quot;RunRoot&quot;: &quot;/run/containers/storage&quot;
    }
}
</pre>

<p>Run buildah info and retrieve only the store information:</p>

<pre>$ buildah info --format={{&quot;.store&quot;}}
map[GraphOptions:[overlay.override_kernel_check=true] GraphStatus:map[Backing Filesystem:extfs Supports d_type:true Native Overlay Diff:true] ImageStore:map[number:1] ContainerStore:map[number:2] GraphRoot:/var/lib/containers/storage RunRoot:/run/containers/storage GraphDriverName:overlay]
</pre>
 <h2>SEE ALSO</h2>
<p>buildah(1)</p>

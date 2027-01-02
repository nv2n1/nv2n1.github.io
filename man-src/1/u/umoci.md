---
title: "umoci(1)"
name: "umoci"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umoci/"
description: "umoci – umoci modifies Open Container images"
---

<p>Aleksa Sarai SEPTEMBER 2018</p> <h2>NAME</h2>
<p>umoci - umoci modifies Open Container images</p>

 <h2>SYNOPSIS</h2>
<pre><code>umoci [--help|-h] [--version|-v] [--log={debug|info|warn|error|fatal}] [--verbose] command [args]</code></pre><h2>DESCRIPTION</h2>
<p><b>umoci</b> is a tool that allows for high-level modification of an OCI image layout and its tagged images. While <b>umoci</b> attempts to abstract the OCI image specification specifics, it is recommended that users of this tool read through the specification ⟨https://github.com/opencontainers/image-spec⟩ to make sure they understand the rough idea.</p>

<p><b>umoci</b> is unique in that it is, at the time of writing, the first tool to allow for arbitrary modification of an OCI image in a high-level fashion (where all of the different blobs in an OCI image are all managed by <b>umoci</b> when doing a high-level operation such as <b>umoci-repack</b>(1)).</p>

 <h2>GLOBAL OPTIONS</h2>
<p><b>--help, -h</b> <br/> Print usage statement.</p>

<p><b>--version, -v</b> <br/> Print the version.</p>

<p><b>--cpu-profile</b>=<i>filename</i> <br/> Generate a CPU profile during umoci's execution and save it to <i>filename</i>. <br/> This file is stored in Go's pprof ⟨https://golang.org/pkg/runtime/pprof/⟩ format and can be analysed using <i>go</i> <br/> <i> tool pprof</i> or similar tools.</p>

<p><b>--log</b>={<i>debug</i>|<i>info</i>|<i>warn</i>|<i>error</i>|<i>fatal</i>} <br/> Set the logging level. The default is &quot;warn&quot;.</p>

<p><b>--verbose</b> <br/> Alias for <b>--log=info</b>.</p>

 <h2>COMMANDS</h2>
<p><b>init</b> <br/> Create a new OCI layout. See <b>umoci-init</b>(1) for more detailed usage <br/> information.</p>

<p><b>new</b> <br/> Creates a blank tagged OCI image. See <b>umoci-new</b>(1) for more detailed <br/> usage information.</p>

<p><b>unpack</b> <br/> Unpacks a tagged image into an OCI runtime bundle. See <b>umoci-unpack</b>(1) <br/> for more detailed usage information.</p>

<p><b>repack</b> <br/> Repacks an OCI runtime bundle into a tagged image. See <b>umoci-repack</b>(1) <br/> for more detailed usage information.</p>

<p><b>config</b> <br/> Modifies the image configuration of an OCI image. See <b>umoci-config</b>(1) for <br/> more detailed usage information.</p>

<p><b>stat</b> <br/> Displays status information of an image manifest. See <b>umoci-stat</b>(1) for <br/> more detailed usage information.</p>

<p><b>tag</b> <br/> Creates a new tag in an OCI image. See <b>umoci-tag</b>(1) for more detailed <br/> usage information.</p>

<p><b>remove, rm</b> <br/> Removes a tag from an OCI image. See <b>umoci-remove</b>(1) for more detailed <br/> usage information.</p>

<p><b>list, ls</b> <br/> Lists the set of tags in an OCI image. See <b>umoci-list</b>(1) for more <br/> detailed usage information.</p>

<p><b>gc</b> <br/> Garbage collects all unreferenced OCI image blobs. See <b>umoci-gc</b>(1) for <br/> more detailed usage information.</p>

 <h2>SEE ALSO</h2>
<p><b>umoci-init</b>(1), <b>umoci-new</b>(1), <b>umoci-unpack</b>(1), <b>umoci-repack</b>(1), <b>umoci-config</b>(1), <b>umoci-stat</b>(1), <b>umoci-tag</b>(1), <b>umoci-remove</b>(1), <b>umoci-list</b>(1), <b>umoci-gc</b>(1), <b><a href="/docs/linux/man/1-skopeo/">skopeo</a></b>(1)</p>

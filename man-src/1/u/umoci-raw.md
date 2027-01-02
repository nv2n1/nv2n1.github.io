---
title: "umoci-raw(1)"
name: "umoci-raw"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umoci-raw/"
description: "umoci raw – Advanced internal image tooling"
---

<p>Aleksa Sarai SEPTEMBER 2018</p> <h2>NAME</h2>
<p>umoci raw - Advanced internal image tooling</p>

 <h2>SYNOPSIS</h2>
<pre><code>umoci raw command [args]</code></pre><h2>DESCRIPTION</h2>
<p><b>umoci-raw</b>(1) is a subcommand that contains further subcommands specifically intended for &quot;advanced&quot; usage of <b>umoci</b>(1). Unless you are familiar with the details of the OCI image specification, or otherwise understand what the implications of using these features is, it is not recommended. The top-level tools (<b>umoci-unpack</b>(1) and so on) should be sufficient for most use-cases.</p>

 <h2>COMMANDS</h2>
<p><b>runtime-config, config</b> <br/> Generate an OCI runtime configuration for an image, without the rootfs. See <br/> <b>umoci-raw-runtime-config</b>(1) for more detailed usage information.</p>

 <h2>SEE ALSO</h2>
<p><b>umoci</b>(1), <b>umoci-raw-add-layer</b>(1), <b>umoci-raw-runtime-config</b>(1), <b>umoci-raw-unpack</b>(1)</p>

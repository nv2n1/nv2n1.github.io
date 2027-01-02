---
title: "oci-image-tool(1)"
name: "oci-image-tool"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oci-image-tool/"
description: "oci-image-tool – OCI (Open Container Initiative) image tools"
---

<p>OCI Community JULY 2016</p> <h2>NAME</h2>
<p>oci-image-tool - OCI (Open Container Initiative) image tools</p>

 <h2>SYNOPSIS</h2>
<p>oci-image-tool [OPTIONS] COMMAND [arg...]</p><p>oci-image-tool [--help|-v|--version]</p><h2>DESCRIPTION</h2>
<p>oci-image-tool is a collection of tools for working with the OCI image specification ⟨https://github.com/opencontainers/image-spec⟩.</p>

 <h2>OPTIONS</h2>
<p><b>--help</b> <br/> Print usage statement.</p>

<p><b>--debug</b> <br/> Enable debug output</p>

<p><b>-v</b>, <b>--version</b> <br/> Print version information.</p>

 <h2>COMMANDS</h2>
<p><b>validate</b> <br/> Validate the given file(s) against the OCI image specification <br/> See <b>oci-image-tool-validate</b>(1) for full documentation on the <b>validate</b> command.</p>

<p><b>unpack</b> <br/> Unpack the file which against the OCI image specification into a bundle directory. <br/> See <b>oci-image-tool-unpack</b>(1) for full documentation on the <b>unpack</b> command.</p>

<p><b>create</b> <br/> Create an OCI runtime bundle <br/> See <b>oci-image-tool-create</b>(1) for full documentation on the <b>create</b> command.</p>

 <h2>SEE ALSO</h2>
<p><b>oci-image-tool-validate</b>(1), <b>oci-image-tool-unpack</b>(1), <b>oci-image-tool-create</b>(1)</p>

 <h2>HISTORY</h2>
<p>Sept 2016, Originally compiled by Antonio Murdaca (runcom at redhat dot com)</p>

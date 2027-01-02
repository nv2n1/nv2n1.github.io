---
title: "mtp_custom(3)"
name: "mtp_custom"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_custom/"
description: "libmtp – custom"
---

<p>libmtp – custom</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int LIBMTP_Custom_Operation (LIBMTP_mtpdevice_t *, uint16_t, int,...)</code></pre> <h2>Function Documentation</h2> <h3>int LIBMTP_Custom_Operation (<b>LIBMTP_mtpdevice_t</b> * device, uint16_t code, int n_param, ...)</h3>
<p>Issue custom (e.g. vendor specific) operation (without data phase)</p>
<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the device to send custom operation to.
<br/>
<i>code</i> operation code to send.
<br/>
<i>n_param</i> number of parameters passed.
<br/>
<i>...</i> uint32_t operation specific parameters.</p>
<p>References <b>LIBMTP_mtpdevice_struct::params</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>

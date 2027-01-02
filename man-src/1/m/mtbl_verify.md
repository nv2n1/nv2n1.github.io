---
title: "mtbl_verify(1)"
name: "mtbl_verify"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtbl_verify/"
description: "mtbl_verify – verify integrity of an MTBL file's data and index blocks"
---

<p>mtbl_verify – verify integrity of an MTBL file's data and index blocks</p> <h2>SYNOPSIS</h2>
<pre><code>mtbl_verify FILE [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p><b>mtbl_verify</b>(1) verifies the embedded data and index block checksums in the MTBL files specified on the command line.</p>
<p>Each filename specified on the command line will be verified, and a message indicating whether each file passed or failed will be printed to stdout. If a file fails, additional information about the failure will be printed to stderr.</p>
<p>If stdout is a terminal or the <b>-p</b> option is provided, periodic progress indications for successful verification will be printed for every 10,000 blocks and at the final block..</p>

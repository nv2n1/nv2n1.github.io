---

title: "ffado-diag(1)"
name: "ffado-diag"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffado-diag/"
description: "ffado-diag – print system diagnostic information related to FFADO."
---

<p>ffado-diag – print system diagnostic information related to FFADO.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ffado-diag[--static|-V|--version|--usage]</code></pre><h2>DESCRIPTION</h2>
<p><b>ffado-diag</b> prints out an extensive collection of diagnostic information about the computer it is run on. Information included is the FFADO version number, the version number of libraries which FFADO depends on, the FireWire interface card, interrupt usage, and so on. This is useful for developers to know when giving support via the FFADO mailing lists. For anything other than trivial issues, the output of <b>ffado-diag</b> will be one of the first things asked fro when debugging a problem.</p>
 <h2>OPTIONS</h2>
<p><b>-V</b>, <b>--version</b> Display version information. <b>--usage</b> Print a short usage message and exit. <b>--static</b> Only display executable paths and libraries.</p>

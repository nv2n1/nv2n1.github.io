---
title: "ckb-next-dev-detect(1)"
name: "ckb-next-dev-detect"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ckb-next-dev-detect/"
description: "ckb-next-dev-detect – generate a ckb device summary for bug reports"
---

<p>ckb-next-dev-detect – generate a ckb device summary for bug reports</p> <h2>SYNOPSIS</h2>
<pre><code>ckb-next-dev-detect [--nouserinput]</code></pre><h2>DESCRIPTION</h2>
<p><b>ckb-next-dev-detect</b> generates a report of the current platform including kernel, qt, and xdg version, journalctl output, and the date. The report is output to ckb-next-dev-detect-report.gz in the current/working directory.</p>
<p>Submit the bug and report to <i>https://github.com/ckb-next/ckb-next/issues</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--nouserinput</b></dt> 
<dd>Changes the output directory to /tmp instead of the current/working directory and inhibits some messages to stdout.</dd>
</dl>

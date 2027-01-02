---
title: "secil2conf(8)"
name: "secil2conf"
section: "8"
letter: "s"
url: "/docs/linux/man/8-secil2conf/"
description: "secil2conf – invoke the SELinux Common Intermediate Language (CIL) to policy.conf converter"
---

<p>secil2conf – invoke the SELinux Common Intermediate Language (CIL) to policy.conf converter</p> <h2>SYNOPSIS</h2>
<pre><code>secil2conf [OPTION...] file</code></pre><h2>DESCRIPTION</h2>
<p><i>secil2conf</i> invokes the CIL to policy.conf converter with the specified <i>argument</i>s.</p> <h2>OPTIONS</h2>
<p><b>-o, --output=&lt;file&gt;</b></p>
<p>Write policy.conf to <i>file</i> (default: policy.conf)</p>
<p><b>-M, --mls true|false</b></p>
<p>Build an mls policy.conf. Must be <b>true</b> or <b>false</b>. This will override the <b>(mls </b><b></b><i>boolean</i><b>)</b> statement if present in the policy.</p>
<p><b>-P, --preserve-tunables</b></p>
<p>Treat tunables as booleans.</p>
<p><b>-Q, --qualified-names</b></p>
<p>Allow names containing dots (qualified names). Blocks, blockinherits, blockabstracts, and in-statements will not be allowed.</p>
<p><b>-v, --verbose</b></p>
<p>Increment verbosity level.</p>
<p><b>-h, --help</b></p>
<p>Display usage information.</p> <h2>SEE ALSO</h2>
<p><b>secilc</b>(8), <b><a href="/docs/linux/man/8-sestatus/">sestatus</a></b>(8)</p>
<p>HTML documentation describing the CIL language statements is available starting with <i>docs/html/index.html</i>.</p>
<p>PDF documentation describing the CIL language statements is available at: <i>docs/pdf/CIL_Reference_Guide.pdf</i>.</p>
<p>There is a CIL Design Wiki at: <b>http://github.com/SELinuxProject/cil/wiki</b> that describes the goals and features of the CIL language.</p> <h2>AUTHOR</h2>
<p><b>James Carter</b></p>

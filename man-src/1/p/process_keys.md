---
title: "process_keys(1)"
name: "process_keys"
section: "1"
letter: "p"
url: "/docs/linux/man/1-process_keys/"
description: "process_keys – Web of Trust analysis"
---

<p>process_keys – Web of Trust analysis</p>
 <h2>SYNTAX</h2>
<p><b>process_keys</b> [ <b>-S</b> ]</p>
 <h2>DESCRIPTION</h2>
<p><i>process_keys</i> takes the output from <b><a href="/docs/linux/man/1-pgpring/">pgpring</a></b>(1) and turns it into suitable input for <b>keyanalyze</b>(1).</p>
<p><b>pgpring</b> must be called with the <b>-S</b> option to also dump signatures.</p>
<p>It acts as a filter, reading from stdin and writing to stdout.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-S</b></dt> 
<dd>Accept keys that are not selfsigned. Not recommended.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Thomas Roessler &lt;roessler@does-not-exist.org&gt;</p>

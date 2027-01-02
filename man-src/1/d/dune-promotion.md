---
title: "dune-promotion(1)"
name: "dune-promotion"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dune-promotion/"
description: "dune-promotion – Control how changes are propagated back to source code."
---

<p>dune-promotion – Control how changes are propagated back to source code.</p> <h2>SYNOPSIS</h2>
<pre><code>dune promotion COMMAND …</code></pre><h2>COMMANDS</h2>
<dl> 
<dt><b>apply</b> [<i>OPTION</i>]… [<i>FILE</i>]…</dt> 
<dd>Promote files from the last run</dd> 
<dt><b>diff</b> [<i>OPTION</i>]… [<i>FILE</i>]…</dt> 
<dd>List promotions to be applied</dd> 
<dt><b>list</b> [<i>OPTION</i>]… [<i>FILE</i>]…</dt> 
<dd>List promotions files</dd> 
<dt><b>show</b> [<i>OPTION</i>]… [<i>FILE</i>]…</dt> 
<dd>Display contents of a corrected file</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt><b>--help</b>[=<i>FMT</i>] (default=<b>auto</b>)</dt> 
<dd>Show this help in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>dune promotion</b> exits with:</p>
<dl> 
<dt>0</dt> 
<dd>on success.</dd> 
<dt>1</dt> 
<dd>if an error happened.</dd> 
<dt>130</dt> 
<dd>if it was interrupted by a signal.</dd>
</dl> <h2>SEE ALSO</h2>
<p>dune(1)</p>

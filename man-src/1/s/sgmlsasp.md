---
title: "sgmlsasp(1)"
name: "sgmlsasp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sgmlsasp/"
description: "sgmlsasp – translate output of sgmls using ASP replacement files"
---

<p>sgmlsasp – translate output of sgmls using ASP replacement files</p> <h2>SYNOPSIS</h2>
<pre><code>sgmls [-n] replacement_file...</code></pre><h2>DESCRIPTION</h2>
<p><i>sgmlsasp</i> translates the standard input using the specification in <i>replacement_file...</i> and writes the result to the standard output. The standard input must be in the format output by <i>sgmls</i>. Each replacement file must be in the format of an Amsterdam SGML parser (ASP) replacement file; this format is described in the ASP documentation. Duplicate replacements are silently ignored. The <b>-n</b> option disables upper-case substitution (folding) for names in replacement files; this option should be used with concrete syntaxes that do not specify upper-case substitution for general names (that is, names that are not entity names).</p> <h2>BUGS</h2>
<p>References to external data entities are ignored. (Support for external data entities is not implemented in ASP.)</p> <h2>SEE ALSO</h2>
<p><i>sgmls</i>(1)</p>

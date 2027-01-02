---
title: "Catmandu::Exporter::Breaker::Parser::pica(3)"
name: "catmandu-exporter-breaker-parser-pica"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-breaker-parser-pica/"
description: "Catmandu::Exporter::Breaker::Parser::pica – handler for PICA+ format"
---

<p>Catmandu::Exporter::Breaker::Parser::pica – handler for PICA+ format</p> <h2>DESCRIPTION</h2>
<p>This Catmandu::Breaker handler breaks PICA+ format. Each path consists of a PICA tag, optionally followed by the occurrence in brackets, followed by the subfield code. This path format equals the format used by PICA::Path, and Catmandu Fix methods such as Catmandu::Fix::pica_map.</p>

<pre> C&lt;/&gt; and the occurrence, followed by C&lt;$&gt; and
the subfield code.
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::PICA</p>
<p>PICA::Data</p>

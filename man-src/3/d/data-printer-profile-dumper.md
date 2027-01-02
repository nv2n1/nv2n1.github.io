---
title: "Data::Printer::Profile::Dumper(3)"
name: "data-printer-profile-dumper"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-printer-profile-dumper/"
description: "Data::Printer::Profile::Dumper – use DDP like Data::Dumper"
---

<p>Data::Printer::Profile::Dumper – use DDP like Data::Dumper</p> <h2>SYNOPSIS</h2>
<p>While loading Data::Printer:</p><pre><code>    use DDP profile =&gt; 'Dumper';</code></pre><p>While asking for a print:</p><pre><code>    p $var, profile =&gt; 'Dumper';</code></pre><p>or in your ".dataprinter" file:</p><pre><code>    profile = Dumper</code></pre><h2>DESCRIPTION</h2>
<p>This profile tries to simulate Data::Dumper's output as closely as possible, using Data::Printer, even skipping types unsupported by Data::Dumper like lvalues and formats.</p>
<p>It's not guaranteed to be 100% accurate, but hopefully it's close enough :)</p> <h3>Notable Diferences from Data::Dumper</h3>
<p>It's important to notice that this profile tries to emulate Data::Dumper's <i>output</i>, NOT its behaviour. As such, some things are still happening in a much DDP-ish way.</p>
<p>* no $VAR2, ... * return value * prototypes * still called 'p' (say alias = 'Dumper' if you want) * arg is always a reference, so on the top level, references to scalars will be rendered as scalars. References to references and inner references will be rendered properly.</p> <h2>SEE ALSO</h2>
<p>Data::Printer Data::Dumper</p>

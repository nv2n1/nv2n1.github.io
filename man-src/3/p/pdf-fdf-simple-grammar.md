---
title: "PDF::FDF::Simple::Grammar(3)"
name: "pdf-fdf-simple-grammar"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fdf-simple-grammar/"
description: "PDF::FDF::Simple::Grammar – Precompiled grammar for PDF::FDF::Simple"
---

<p>PDF::FDF::Simple::Grammar – Precompiled grammar for PDF::FDF::Simple</p> <h2>DESCRIPTION</h2>
<p>This is the precompiled grammar. It is generated from</p>

<pre>  lib/auto/PDF/FDF/Simple/grammar
</pre>
<p>using</p>

<pre>  ./Build grammar
</pre>
<p>usually done by the maintainer or a developer.</p> <h2>Developing without precompile</h2>
<p>You can avoid using the precompiled grammar and use the raw &quot;grammar&quot; file by setting this environment variable to a true value:</p>

<pre>  export PDF_FDF_SIMPLE_IGNORE_PRECOMPILED_GRAMMAR=1
</pre>
<p>This is useful if you want to work on the grammar without the need to precompile everytime.</p>
<p>The path to the grammar file is determined using File::ShareDir in the respective &quot;lib/auto/&quot; subdirectory that belongs to the currently used module, depending on @INC. So when you get confused, e.g., by seemingly non-working changes, check which grammar file it is using. Some typical different @INCs are used with:</p>

<pre>  prove -l t/*.t               # ./lib/
  prove -b t/*.t               # ./blib/
  ./Build test                 # ./blib/
  perl -MPDF::FDF::Simple ...  # perl's @INC
</pre>

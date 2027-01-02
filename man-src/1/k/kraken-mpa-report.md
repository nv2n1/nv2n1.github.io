---
title: "kraken-mpa-report(1)"
name: "kraken-mpa-report"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kraken-mpa-report/"
description: "kraken-mpa-report – assigning taxonomic labels to short DNA sequences"
---

<p>kraken-mpa-report – assigning taxonomic labels to short DNA sequences</p> <h2>SYNOPSIS</h2>
<pre><code>kraken-mpa-report [--db KRAKEN_DB_NAME] [options] &lt;kraken output file(s)&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--db</b> NAME</dt> 
<dd>Name of Kraken database (default: none)</dd> 
<dt><b>--show-zeros</b></dt> 
<dd>Display taxa even if they lack a read in any sample</dd> 
<dt><b>--header-line</b></dt> 
<dd>Display a header line indicating sample IDs (sample IDs are the filenames)</dd> 
<dt><b>--intermediate-ranks</b></dt> 
<dd>Display taxa not at the standard ranks with x__ prefix</dd>
</dl>

---
title: "cif_adjust_journal_name_volume(1)"
name: "cif_adjust_journal_name_volume"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_adjust_journal_name_volume/"
description: "cif_adjust_journal_name_volume – parse a CIF file, update the journal name and journal volume based on heuristics and output the updated file to STDOUT. The following heuristic is applied: if journal volume starts..."
---

<p>cif_adjust_journal_name_volume – parse a CIF file, update the journal name and journal volume based on heuristics and output the updated file to STDOUT. The following heuristic is applied: if journal volume starts with a letter, add this letter to the journal name, and leave journal volume purely numeric.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_adjust_journal_name_volume --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Parse a CIF file, update the journal name and journal volume based on heuristics and output the updated file to STDOUT.</p>
<p>The following heuristic is applied: if journal volume starts with a letter, add this letter to the journal name, and leave journal volume purely numeric.</p>
 <h2>OPTIONS</h2>
<p>--keep-tag-order <br/> Keep the original tag order in CIF file (default).</p>
<p>--sort-tags <br/> Reorder tags in CIF file according to COD.</p>

<p>--use-perl-parser <br/> Use Perl parser to parse CIF files.</p>
<p>--use-c-parser <br/> Use C parser to parse CIF files (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_adjust_journal_name_volume bugs using e-mail: cod-bugs@ibt.lt</p>

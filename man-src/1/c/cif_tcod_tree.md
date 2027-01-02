---
title: "cif_tcod_tree(1)"
name: "cif_tcod_tree"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_tcod_tree/"
description: "cif_tcod_tree – prepare a calculation tree from descriptions in TCOD CIF file."
---

<p>cif_tcod_tree – prepare a calculation tree from descriptions in TCOD CIF file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_tcod_tree --options input1.cif input2.cif</code></pre><h2>DESCRIPTION</h2>
<p>Prepare a calculation tree from descriptions in TCOD CIF file.</p>
 <h2>OPTIONS</h2>
<p>-o, --output-dir out/ <br/> Base path of the created tree.</p>

<p>--no-outputs <br/> Do not extract files of role 'output'.</p>

<p>--dry-run <br/> Do not create any folders and files, just extract <br/> the files and compare their checksums.</p>

<p>-l, --list <br/> Print the list of created folders and files.</p>

<p>--use-perl-parser <br/> Use Perl parser for CIF parsing.</p>

<p>--use-c-parser <br/> Use Perl &amp; C parser for CIF parsing (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_tcod_tree bugs using e-mail: cod-bugs@ibt.lt</p>

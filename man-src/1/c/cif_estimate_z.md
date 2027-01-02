---
title: "cif_estimate_Z(1)"
name: "cif_estimate_z"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_estimate_z/"
description: "cif_estimate_Z – calculate Z value (i.e. the number of \"chemical formula units\" in the unit cell) using the provided cell volume, crystal density and molecular weight."
---

<p>cif_estimate_Z – calculate Z value (i.e. the number of &quot;chemical formula units&quot; in the unit cell) using the provided cell volume, crystal density and molecular weight.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_estimate_Z --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Calculate Z value (i.e. the number of &quot;chemical formula units&quot; in the unit cell) using the provided cell volume, crystal density and molecular weight.</p>
 <h2>OPTIONS</h2>
<p>--use-perl-parser <br/> Use development CIF parser written in Perl.</p>
<p>--use-c-parser <br/> Use faster C/Yacc CIF parser. Default.</p>

<p>--allow-fractional-z <br/> Output also fractional Z values. They most probably <br/> indicate errors, but might be needed for data checks.</p>

<p>--disallow-fractional-z <br/> Treat fractional Z values as errors. Default.</p>

<p>-c, --always-continue <br/> Continue processing and return successful return status <br/> even if errors are diagnosed.</p>

<p>-c-, --always-die <br/> Stop and return error status if errors are diagnosed.</p>

<p>--continue-on-errors <br/> Do not terminate script if errors are raised.</p>

<p>--die-on-errors <br/> Terminate script immediately if errors are raised. <br/> Default.</p>

<p>--print-header <br/> Print TSV stream header (column names).</p>

<p>--no-header <br/> Do not print TSV header. Default.</p>

<p>--print-datablock-name</p>
<p>--print-data-block-name <br/> Print the name of the data block and the file name.</p>

<p>--no-datablock-name</p>
<p>--no-data-block-name <br/> Do not print data block name. Default.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_estimate_Z bugs using e-mail: cod-bugs@ibt.lt</p>

---
title: "cif_create_AMCSD_pressure_temp_tags(1)"
name: "cif_create_amcsd_pressure_temp_tags"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_create_amcsd_pressure_temp_tags/"
description: "cif_create_AMCSD_pressure_temp_tags – parse a CIF file, determine pressure and temperature tag values from the values of other tags. Designed for CIFs from AMCSD."
---

<p>cif_create_AMCSD_pressure_temp_tags – parse a CIF file, determine pressure and temperature tag values from the values of other tags. Designed for CIFs from AMCSD.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_create_AMCSD_pressure_temp_tags --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Parse a CIF file, determine pressure and temperature tag values from the values of other tags. Designed for CIFs from AMCSD.</p>
 <h2>OPTIONS</h2>
<p>--keep-tag-order <br/> Keep the original tag order in CIF file (default).</p>
<p>--sort-tags <br/> Reorder tags in CIF file according to COD.</p>

<p>--use-perl-parser <br/> Use Perl parser to parse CIF files.</p>
<p>--use-c-parser <br/> Use C parser to parse CIF files (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_create_AMCSD_pressure_temp_tags bugs using e-mail: cod-bugs@ibt.lt</p>
